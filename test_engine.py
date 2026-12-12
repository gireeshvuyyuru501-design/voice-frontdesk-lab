import json
import unittest
from pathlib import Path
from engine import run


class ScenarioTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("example.json").read_text(encoding="utf8"))

    def test_example(self):
        result = run(self.data)
        self.assertTrue(result['summary']=='Slot held', result)

    def test_alternate(self):
        data = self.data
        data['transcript']='Book 18:00'
        result = run(data)
        self.assertTrue(result['summary']=='Unavailable', result)

    def test_missing_fields(self):
        with self.assertRaises((ValueError, KeyError)):
            run({})
