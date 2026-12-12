import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("mobile_meter", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/mobile_meter.py")
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class MeterTests(unittest.TestCase):
    def test_registers_separate(self):
        rows = api.parse_meter_history('[{"Registers":"1.8.0","Index":100},{"Registers":"2.8.0","Index":20},{"Registers":"other","Index":"3"}]')
        self.assertEqual([(r["Registers"], r["Index"]) for r in rows], [("1.8.0", 100), ("2.8.0", 20), ("other", "3")])

    def test_missing_not_zero(self):
        rows = api.parse_meter_history([{}, {"Index": 0}, {"Index": "null"}])
        self.assertEqual([r["Index"] for r in rows], [None, 0, None])

    def test_counter_identity(self):
        rows = api.parse_meter_history([{"CounterSeries": "A", "Index": 1}, {"CounterSeries": "B", "Index": 1}])
        self.assertEqual([r["CounterSeries"] for r in rows], ["A", "B"])

    def test_bad_history(self):
        for value in ("bad", {}, [1], [{"Index": True}], [{"Registers": []}]):
            with self.subTest(value=value), self.assertRaises(api.MeterFormatError):
                api.parse_meter_history(value)

    def test_window(self):
        result = api.parse_reading_window({"OpeningDate": "22/12/2026", "ClosingDate": "26/12/2026", "Is_Window_Open": "1", "NextMonthOpeningDate": "22/01/2027"})
        self.assertEqual(result["Is_Window_Open"], "1")
        self.assertEqual(result["NextMonthOpeningDate"], "22/01/2027")
        self.assertIsNone(result["NextMonthClosingDate"])
        self.assertNotIn("can_submit", result)

    def test_unknown_window_flag(self):
        self.assertEqual(api.parse_reading_window({"Is_Window_Open": "unknown"})["Is_Window_Open"], "unknown")

    def test_bad_window(self):
        for value in ([], {}, {"Is_Window_Open": True}, "bad"):
            with self.subTest(value=value), self.assertRaises(api.MeterFormatError):
                api.parse_reading_window(value)
