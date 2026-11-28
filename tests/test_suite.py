from qa_tools.models import TestResult
from qa_tools.suite import TestSuite
from pathlib import Path
import json

def test_count_passed():
    actual = TestSuite()
    actual.add(TestResult("testname One","passed", 3.6))
    actual.add(TestResult("testname Two","failed", 4.6))
    actual.add(TestResult("testname Three","passed", 5.6))

    assert actual.count_passed() == 2

# 6. test_slowest_empty: пустой набор даёт None.
def test_slowest_empty():
    actual = TestSuite()

    assert actual.slowest() is None

def test_check_statuses(tmp_path):

    file = tmp_path / "temp_res.json"
    file.write_text(json.dumps([
        {'name':'vad','status': 'blabla','duration': 3.5},
        {'name':'max','status': 'passed','duration': 7.5},
        {'name': 'carlos', 'status': 'failed', 'duration': 6.5}
    ]), encoding = "utf-8")

    suite = TestSuite()
    suite.read_json(file)
    assert suite.count_passed() == 1
