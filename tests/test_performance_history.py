"""Exercise the actual history functions with a small ring and exact CSV cells."""
from common import APP, script
import re
import subprocess

source = script(APP)

def function(name):
    match = re.search(r'(?m)^( +)function ' + name + r'\(', source)
    return source[match.start():source.index('\n' + match[1] + '}', match.end()) + len(match[1]) + 2]

subprocess.run(['node', '-e', '\n'.join([
    "const assert = require('node:assert/strict');",
    "const PERFORMANCE_SAMPLE_LIMIT=3, DASHBOARD_HISTORY_LIMIT=2, PERFORMANCE_COLUMN={UPDATE_FPS:2};",
    "let sampleRows=[], performanceRingHead=0, latestPerformanceRow=null;",
    function('storePerformanceRow'), function('getDashboardFpsHistory'),
    "const rows = [ ['t1','30','1.0','',0], ['t2','30','2.0','0.000',1], ['t3','30','3.0','',0], ['t4','30','4.0','0.0',1] ];",
    "assert.deepEqual(getDashboardFpsHistory(), []);",
    "for(const row of rows) storePerformanceRow(row);",
    "assert.equal(sampleRows.length,3); assert.equal(performanceRingHead,1);",
    "assert.deepEqual(getDashboardFpsHistory(),[3,4]); assert.equal(latestPerformanceRow,rows[3]);",
    "assert.deepEqual(Array.from({length:sampleRows.length},(_,i)=>sampleRows[(performanceRingHead+i)%sampleRows.length]),rows.slice(1).map(r=>r.join(',')));",
])], check=True)
print('Performance history order, wrap and CSV representation verified')
