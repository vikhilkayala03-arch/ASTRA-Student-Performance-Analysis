"""Public-behavior checks against independently read raw CSVs and edge cases."""
from pathlib import Path
from contextlib import closing
import csv
import io
import json
import sqlite3
import sys
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import create_app
from analytics import CHARTS, connect, execute_queries
from preprocess import clean_frame


@pytest.fixture()
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()


@pytest.fixture(scope='module')
def source():
    rows = []
    for filename, subject in [('student-mat.csv','Mathematics'),('student-por.csv','Portuguese')]:
        with (ROOT/'data/raw'/filename).open(newline='', encoding='utf-8') as f:
            rows.extend(dict(row, subject=subject) for row in csv.DictReader(f,delimiter=';'))
    return rows


def test_original_population_and_summary(client, source):
    assert len(source) == 1044
    data = client.get('/api/dashboard').get_json()
    s = data['summary']
    assert s['records'] == len(source)
    assert s['passed_records'] == sum(int(row['G3']) >= 10 for row in source)
    assert s['mean_grade'] == round(sum(int(row['G3']) for row in source)/len(source),2)
    assert s['mean_absences'] == round(sum(int(row['absences']) for row in source)/len(source),2)
    assert s['pass_percent'] == round(100*sum(int(row['G3'])>=10 for row in source)/len(source),2)


@pytest.mark.parametrize('subject,count',[('Mathematics',395),('Portuguese',649)])
def test_subject_population(client, subject, count):
    r=client.get('/api/dashboard',query_string={'subject':subject})
    assert r.status_code==200
    assert r.get_json()['summary']['records']==count


def test_combined_filter_and_export(client, source):
    filters={'subject':'Mathematics','school':'GP','passed':'0','absence_band':'11+'}
    expected=[r for r in source if r['subject']=='Mathematics' and r['school']=='GP' and int(r['G3'])<10 and int(r['absences'])>10]
    s=client.get('/api/dashboard',query_string=filters).get_json()['summary']
    exported=client.get('/api/export.csv',query_string=filters)
    rows=list(csv.DictReader(io.StringIO(exported.get_data(as_text=True))))
    assert s['records']==len(expected)==len(rows)>0
    assert all(r['subject']=='Mathematics' and int(r['G3'])<10 and int(r['absences'])>10 for r in rows)


def test_empty_selection(client):
    d=client.get('/api/dashboard?search=NONEXISTENT').get_json()
    assert d['summary']['records']==0
    assert d['summary']['pass_percent'] is None
    assert all(not q['rows'] for q in d['queries'])
    assert client.get('/api/chart/attendance.png?search=NONEXISTENT').data.startswith(b'\x89PNG')


@pytest.mark.parametrize('url',['/api/dashboard?school=wrong','/api/records?page=-1','/api/records?page=abc','/api/dashboard?passed=2','/api/dashboard?subject=Science','/api/dashboard?search='+('a'*41)])
def test_invalid_requests(client,url):
    assert client.get(url).status_code==400


def test_parameterized_search_and_database_integrity(client):
    attack="' OR 1=1 --"
    assert client.get('/api/records',query_string={'search':attack}).get_json()['total']==0
    with closing(connect(ROOT/'data/student_performance.db')) as db:
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert db.execute('SELECT COUNT(*) FROM course_records').fetchone()[0]==1044
        with pytest.raises(sqlite3.OperationalError):
            db.execute("DELETE FROM course_records")


def test_pagination_and_search(client):
    a=client.get('/api/records?page=1').get_json()
    b=client.get('/api/records?page=2').get_json()
    assert len(a['rows'])==len(b['rows'])==20
    assert not(set(r['record_id'] for r in a['rows']) & set(r['record_id'] for r in b['rows']))
    match=client.get('/api/records?search=MAT-0001').get_json()
    assert match['total']==1 and match['rows'][0]['record_id']=='MAT-0001'
    assert len(client.get('/api/records?page=53').get_json()['rows'])==4
    assert client.get('/api/records?page=54').get_json()['rows']==[]


@pytest.mark.parametrize('name',list(CHARTS))
def test_six_actual_charts(client,name):
    response=client.get(f'/api/chart/{name}.png?subject=Mathematics')
    assert response.status_code==200
    assert response.mimetype=='image/png' and len(response.data)>10000
    assert response.data.startswith(b'\x89PNG\r\n\x1a\n')


def test_query_results_saved_and_live(client):
    live=client.get('/api/dashboard').get_json()['queries']
    saved=json.loads((ROOT/'reports/sql_results.json').read_text())
    assert len(live)==8 and live==saved
    assert sum(r['records'] for r in live[0]['rows'])==1044
    assert sum(r['records'] for r in live[1]['rows'])==1044
    assert all(r['G3']<10 and r['absences']>10 for r in live[4]['rows'])


def test_home_assets_and_unknown_chart(client):
    assert b'Every mark.' in client.get('/').data
    assert client.get('/static/app.js').status_code==200
    assert client.get('/static/style.css').status_code==200
    assert client.get('/health').get_json()=={'status':'ok','records':1044}
    assert client.get('/api/chart/unknown.png').status_code==404
    assert client.post('/api/dashboard').status_code==405


def test_preprocessing_missing_invalid_duplicates_and_extremes():
    raw=pd.read_csv(ROOT/'data/raw/student-mat.csv',sep=';').head(7).copy()
    raw.loc[0,'school']=' gp '
    raw.loc[0,'sex']=' f '
    raw.loc[1,'age']=None
    raw.loc[2,'G3']=None
    raw.loc[3,'absences']=-1
    raw.loc[4,'G3']=0
    raw.loc[4,'absences']=75
    raw.loc[5,'G2']=21
    raw=pd.concat([raw,raw.iloc[[6]]],ignore_index=True)
    clean,a=clean_frame(raw,'Mathematics')
    assert a['exact_duplicates_removed']==1
    assert a['invalid_or_missing_critical_rows_removed']==3
    assert a['imputed_cells']['age']==1
    assert len(clean)==4 and clean.isna().sum().sum()==0
    assert clean.iloc[0]['school']=='GP' and clean.iloc[0]['sex_encoded']==0
    assert clean.G3.eq(0).sum()==1 and clean.absences.max()==75
    assert clean.loc[clean.G3.eq(0),'passed'].iloc[0]==0


def test_grade_boundaries_and_encoding():
    raw=pd.read_csv(ROOT/'data/raw/student-mat.csv',sep=';').head(3).copy()
    raw['G3']=[9,10,20]
    raw.loc[0,'internet']=' YES '
    raw.loc[1,'sex']='?'
    clean,_=clean_frame(raw,'Mathematics')
    assert clean.passed.tolist()==[0,1,1]
    assert clean.final_percent.tolist()==[45,50,100]
    assert clean.internet_encoded.iloc[0]==1 and clean.sex_encoded.iloc[1]==-1


def test_schema_rejects_invalid_grade(tmp_path):
    with sqlite3.connect(tmp_path/'test.db') as db:
        db.executescript((ROOT/'sql/schema.sql').read_text())
        frame=pd.read_csv(ROOT/'data/cleaned_records.csv').head(1)
        frame.loc[0,'G3']=99
        cols=','.join(frame.columns)
        with pytest.raises(sqlite3.IntegrityError):
            db.execute(f'INSERT INTO course_records ({cols}) VALUES ({",".join("?" for _ in frame.columns)})', frame.iloc[0].tolist())
