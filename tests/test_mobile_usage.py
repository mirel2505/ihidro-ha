import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("mobile_usage", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/mobile_usage.py")
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)
KEY = "objUsageGenerationResultSetTwo"


class UsageTests(unittest.TestCase):
    def test_import_export_separate(self):
        result = api.parse_usage_payload({KEY: [{"UsageValue": "12.3", "GenerationValue": "4.5", "DemandValue": "2"}]})
        self.assertEqual(result["periods"][0]["UsageValue"], "12.3")
        self.assertEqual(result["periods"][0]["GenerationValue"], "4.5")
        self.assertEqual(result["periods"][0]["DemandValue"], "2")

    def test_nested_json(self):
        result = api.parse_usage_payload(json.dumps({KEY: '[{"UsageDate":"01/12/2026"}]', "objUsageGenerationResultSetOne": '[{"FromDate":"01/12/2026","ToDate":"31/12/2026"}]'}))
        self.assertEqual(result["bounds"][0]["ToDate"], "31/12/2026")
        self.assertEqual(result["periods"][0]["UsageDate"], "01/12/2026")

    def test_missing_not_zero(self):
        row = api.parse_usage_payload({KEY: [{"UsageValue": "0", "GenerationValue": "null"}]})["periods"][0]
        self.assertEqual(row["UsageValue"], "0")
        self.assertIsNone(row["GenerationValue"])
        self.assertIsNone(row["DemandValue"])

    def test_no_aggregation(self):
        rows = [{"UsageValue": "1"}, {"UsageValue": "1"}]
        self.assertEqual(len(api.parse_usage_payload({KEY: rows})["periods"]), 2)

    def test_empty(self):
        self.assertEqual(api.parse_usage_payload({KEY: []}), {"periods": [], "bounds": None})

    def test_bad_shapes(self):
        for payload in ({}, "bad", {KEY: "bad"}, {KEY: [1]}, {KEY: [{"UsageValue": True}]}, {KEY: [], "objUsageGenerationResultSetOne": {}}):
            with self.subTest(payload=payload), self.assertRaises(api.UsageFormatError):
                api.parse_usage_payload(payload)

    def test_private_fields_not_returned(self):
        result = api.parse_usage_payload({KEY: [{"UsageValue": "1", "CustomerId": "SECRET"}]})
        self.assertNotIn("SECRET", repr(result))
