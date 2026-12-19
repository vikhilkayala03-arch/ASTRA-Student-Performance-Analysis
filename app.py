"""Astra Student Performance and Attendance Analysis System."""
from pathlib import Path
from contextlib import closing
import csv
import io
import json
import os
from flask import Flask, Response, abort, jsonify, render_template, request
from analytics import CHARTS, cached_chart, connect, execute_queries, summary, where

ROOT = Path(__file__).resolve().parent


def parse_filters(args):
    allowed = {'subject': {'Mathematics', 'Portuguese'}, 'school': {'GP', 'MS'},
               'passed': {'0', '1'}, 'absence_band': {'0', '1-5', '6-10', '11+'}}
    result = {}
    for key, values in allowed.items():
        value = args.get(key, '')
        if value:
            if value not in values:
                abort(400, description=f'Invalid {key}')
            result[key] = int(value) if key == 'passed' else value
    search = args.get('search', '').strip()
    if len(search) > 40:
        abort(400, description='Search must contain at most 40 characters')
    if search:
        result['search'] = search
    return result


def page_number():
    try:
        page = int(request.args.get('page', '1'))
    except ValueError:
        abort(400, description='Invalid page')
    if page < 1 or page > 100000:
        abort(400, description='Invalid page')
    return page


def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = str(database or ROOT / 'data/student_performance.db')
    app.json.sort_keys = False

    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
        return response

    @app.errorhandler(400)
    @app.errorhandler(404)
    def client_error(error):
        return jsonify(error=error.description), error.code

    @app.get('/')
    def index():
        return render_template('index.html')

    @app.get('/health')
    def health():
        with closing(connect(app.config['DATABASE'])) as db:
            count = db.execute('SELECT COUNT(*) FROM course_records').fetchone()[0]
        return jsonify(status='ok', records=count)

    @app.get('/api/dashboard')
    def dashboard():
        filters = parse_filters(request.args)
        queries = execute_queries(app.config['DATABASE'], filters)
        return jsonify(summary=summary(app.config['DATABASE'], filters), queries=queries,
                       charts=CHARTS, filters=filters)

    @app.get('/api/records')
    def records():
        filters, page = parse_filters(request.args), page_number()
        clause, values = where(filters)
        with closing(connect(app.config['DATABASE'])) as db:
            count = db.execute('SELECT COUNT(*) FROM course_records' + clause, values).fetchone()[0]
            rows = db.execute('SELECT record_id, subject, school, G1, G2, G3, absences, passed, grade_change '
                'FROM course_records' + clause + ' ORDER BY record_id LIMIT 20 OFFSET ?', values + [(page - 1)*20]).fetchall()
        return jsonify(rows=[dict(row) for row in rows], page=page, total=count, pages=(count+19)//20)

    @app.get('/api/chart/<name>.png')
    def chart(name):
        if name not in CHARTS:
            abort(404, description='Unknown chart')
        filters = parse_filters(request.args)
        db = Path(app.config['DATABASE'])
        content = cached_chart(str(db), db.stat().st_mtime_ns, name, tuple(sorted(filters.items())))
        return Response(content, mimetype='image/png', headers={'Cache-Control': 'private, max-age=60'})

    @app.get('/api/export.csv')
    def export():
        filters = parse_filters(request.args)
        clause, values = where(filters)
        with closing(connect(app.config['DATABASE'])) as db:
            cursor = db.execute('SELECT * FROM course_records' + clause + ' ORDER BY record_id', values)
            buf = io.StringIO(newline='')
            writer = csv.writer(buf)
            writer.writerow([d[0] for d in cursor.description])
            writer.writerows(cursor.fetchall())
        return Response(buf.getvalue(), mimetype='text/csv', headers={'Content-Disposition': 'attachment; filename=astra_records.csv'})

    @app.get('/api/audit')
    def audit():
        return jsonify(json.loads((ROOT / 'reports/preprocessing_audit.json').read_text(encoding='utf-8')))

    return app


app = create_app()
if __name__ == '__main__':
    from waitress import serve
    serve(app, host=os.environ.get('HOST', '127.0.0.1'), port=int(os.environ.get('PORT', 8000)))
