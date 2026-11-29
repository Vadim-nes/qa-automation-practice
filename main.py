import json
import logging
from _pytest.tmpdir import tmp_path
from qa_tools.models import TestResult
from qa_tools.suite import TestSuite
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")



suite = TestSuite()
suite.read_json()



