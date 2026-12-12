"""Summarize iHidro HAR locally; never output account data or header values."""
import argparse
import json
from urllib.parse import urlsplit

ROUTES = {
    'ihidro.ro': {
        '/portal/default.aspx/validatelogin': 'web_login',
        '/portal/dashboard.aspx': 'web_dashboard',
        '/portal/billdashboard.aspx/loadbilling': 'web_billing',
        '/portal/billdashboard.aspx/bindunpaidinvoicesdetailsingrid': 'web_unpaid',
        '/portal/billinghistory.aspx/loadw2uigriddata': 'web_invoice_history',
        '/portal/indexhistory.aspx/getallpodbind': 'web_pods',
        '/portal/indexhistory.aspx/loadw2uigriddata': 'web_index_history',
        '/portal/usages.aspx/loadusage': 'web_usage',
    },
    'hidroelectrica-svc.smartcmobile.com': {
        '/api/userlogin/validateuserlogin': 'mobile_login',
        '/api/twofactorauthentication/getusertwofactorauthentication': 'mobile_2fa_status',
        '/service/billing/getbill': 'mobile_bill',
        '/service/usage/getusagegeneration': 'mobile_usage',
        '/api/usage/getusagegenerationnew': 'mobile_usage_new',
        '/service/selfmeterreading/getpods': 'mobile_pods',
    },
}
METHODS = {'GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'HEAD', 'OPTIONS'}


def summarize(har):
    result = []
    for entry in har.get('log', {}).get('entries', []):
        request = entry.get('request', {})
        response = entry.get('response', {})
        try:
            url = urlsplit(request.get('url', ''))
            if url.scheme != 'https' or url.username or url.password or url.port not in (None, 443):
                continue
            route = ROUTES.get(url.hostname, {}).get(url.path.lower())
        except (ValueError, TypeError):
            continue
        if not route:
            continue
        method = request.get('method')
        status = response.get('status')
        if not isinstance(method, str) or method not in METHODS:
            method = 'unknown'
        if type(status) is not int or not 100 <= status <= 599:
            status = None
        content = response.get('content', {})
        mime = content.get('mimeType', '').split(';', 1)[0].lower()
        if mime not in {'application/json', 'text/html', 'application/pdf', 'text/plain', 'application/octet-stream'}:
            mime = 'other'
        result.append({'operation': route, 'method': method, 'status': status, 'response_type': mime})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('har', help='Local HAR file; do not upload it')
    args = parser.parse_args()
    try:
        with open(args.har, encoding='utf-8-sig') as file:
            print(json.dumps(summarize(json.load(file)), indent=2))
    except (OSError, ValueError, TypeError, AttributeError):
        parser.exit(1, 'Invalid or unreadable HAR file.\n')


if __name__ == '__main__':
    main()
