import json
import unittest
from inspect_har import summarize


def fixture(url, method='POST', status=200, mime='application/json'):
    return {'request': {'url': url, 'method': method, 'headers': [{'name': 'Authorization', 'value': 'SECRET'}], 'postData': {'text': 'SECRET'}}, 'response': {'status': status, 'content': {'mimeType': mime, 'text': 'SECRET'}}}


def har(*entries):
    return {'log': {'entries': entries}}


class PrivacyTests(unittest.TestCase):
    def test_only_allowlisted_metadata(self):
        item = fixture('https://ihidro.ro/portal/BillDashboard.aspx/LoadBilling?email=SECRET')
        summary = summarize(har(item))
        self.assertEqual(summary, [{'operation': 'web_billing', 'method': 'POST', 'status': 200, 'response_type': 'application/json'}])
        self.assertNotIn('SECRET', json.dumps(summary))

    def test_reject_unrecognized_urls(self):
        for url in ('https://evil.example/portal/BillDashboard.aspx/LoadBilling', 'http://ihidro.ro/portal/BillDashboard.aspx/LoadBilling', 'https://ihidro.ro:444/portal/BillDashboard.aspx/LoadBilling', 'https://user:pass@ihidro.ro/portal/BillDashboard.aspx/LoadBilling', 'https://ihidro.ro/portal/SECRET'):
            with self.subTest(url=url):
                self.assertEqual(summarize(har(fixture(url))), [])

    def test_mobile(self):
        self.assertEqual(summarize(har(fixture('https://hidroelectrica-svc.smartcmobile.com/API/Usage/GetUsageGenerationNew')))[0]['operation'], 'mobile_usage_new')

    def test_invalid_metadata_redacted(self):
        result = summarize(har(fixture('https://ihidro.ro/portal/Dashboard.aspx', 'SECRET', 'SECRET', 'SECRET')))
        self.assertEqual(result, [{'operation': 'web_dashboard', 'method': 'unknown', 'status': None, 'response_type': 'other'}])

    def test_empty(self):
        self.assertEqual(summarize(har()), [])
