"""Execute all numbered SQL analyses and save reviewable results."""
import json
from analytics import ROOT, execute_queries

if __name__ == '__main__':
    results = execute_queries(ROOT/'data/student_performance.db', {})
    (ROOT/'reports/sql_results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    for query in results:
        print('\n'+query['title'])
        print(query['sql'])
        print(json.dumps(query['rows'],indent=2))
