import json
import unittest
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("auth_response", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/auth_response.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
content_kind, inspect_envelope = module.content_kind, module.inspect_envelope


class ResponseTests(unittest.TestCase):
    def test_existing_envelope(self):
        data = {"Table": [{"UtilityAccountNumber": "private"}]}
        parsed, summary, factor = inspect_envelope({"result": {"Data": data}})
        self.assertEqual(parsed, data)
        self.assertIn("Table: listă", summary)
        self.assertNotIn("private", summary)
        self.assertFalse(factor)

    def test_serialized_result_and_data(self):
        parsed, summary, _ = inspect_envelope({"result": json.dumps({"Data": json.dumps({"Table": []})})})
        self.assertEqual(parsed, {"Table": []})
        self.assertIn("result: text; Data: text", summary)

    def test_missing_and_null_data(self):
        for result, expected in (({}, "absent"), ({"Data": None}, "nul"), ({"Data": []}, "listă"), ({"Data": "PRIVATE"}, "text")):
            with self.subTest(result=result):
                data, summary, _ = inspect_envelope({"result": result})
                self.assertIsNone(data)
                self.assertIn("Data: " + expected, summary)
                self.assertNotIn("PRIVATE", summary)

    def test_wrong_envelope_not_accepted(self):
        data, summary, _ = inspect_envelope({"Data": {"Table": []}})
        self.assertIsNone(data)
        self.assertIn("result: absent", summary)

    def test_challenge_every_level(self):
        for body in ({"IsTwoFactor": True}, {"result": {"IsTwoFactor": True}}, {"result": {"Data": {"IsTwoFactor": "unknown"}}}):
            self.assertTrue(inspect_envelope(body)[2])

    def test_no_unknown_keys_or_values(self):
        _, summary, _ = inspect_envelope({"SECRET_KEY": "SECRET", "Status": 987654, "result": {"Message": "SECRET", "Status": 1}})
        self.assertNotIn("SECRET", summary)
        self.assertNotIn("987654", summary)
        self.assertIn("Stare rezultat: 1", summary)

    def test_content_types(self):
        for raw, expected in (("text/html; charset=utf-8", "HTML"), ("application/json", "JSON"), ("application/problem+json", "JSON"), ("text/plain", "text simplu"), ("SECRET", "alt tip"), (None, "necunoscut")):
            self.assertEqual(content_kind(raw), expected)

    def test_oversized_string_rejected(self):
        self.assertIsNone(inspect_envelope({"result": " " * 524289})[0])
