import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("mobile_billing", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/mobile_billing.py")
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class BillingTests(unittest.TestCase):
    def test_summary(self):
        out = api.parse_billing_payload('{"invoicenumber":"0001","billamount":"123,45","duedate":"01/02/2027","rembalance":"-10"}')
        self.assertEqual((out['invoice_number'], out['bill_amount_raw'], out['due_date_raw'], out['remaining_balance_raw']), ('0001', '123,45', '01/02/2027', '-10'))

    def test_missing_is_not_zero(self):
        out = api.parse_billing_payload({'billamount': 'null'})
        self.assertIsNone(out['bill_amount_raw'])
        self.assertIsNone(out['remaining_balance_raw'])

    def test_zero_preserved(self):
        self.assertEqual(api.parse_billing_payload({'billamount': '0'})['bill_amount_raw'], '0')

    def test_encoded_table(self):
        table = json.dumps([{'Status': 'unknown', 'Message': 'private'}, {'BillingDate': '2026-12-01', 'LastPaymentAmount': 10.5, 'LastPaymentDate': '2026-11-30'}])
        out = api.parse_billing_payload({'Table1': table})
        self.assertEqual(out['statuses'], ['unknown'])
        self.assertEqual(out['details'][0]['last_payment_amount_raw'], 10.5)
        self.assertNotIn('private', repr(out))

    def test_repeated_rows_not_aggregated(self):
        out = api.parse_billing_payload({'Table1': [{'LastPaymentAmount': 10}, {'LastPaymentAmount': 20}]})
        self.assertEqual(len(out['details']), 2)

    def test_invalid_shapes(self):
        for data in ('bad', [], {}, {'billamount': True}, {'Table1': '[1]'}, {'Table1': 'broken'}, {'Table1': [{'LastPaymentAmount': {}}]}):
            with self.subTest(data=data), self.assertRaises(api.BillingFormatError):
                api.parse_billing_payload(data)

    def test_no_status_inference(self):
        out = api.parse_billing_payload({'Table1': [{'Status': '1'}]})
        self.assertNotIn('success', out)


if __name__ == '__main__':
    unittest.main()
