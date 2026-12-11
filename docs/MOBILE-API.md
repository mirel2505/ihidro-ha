# Mobile API — checkpoint experimental

Static evidence: base.apk, SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Re-read classes.dex string table: 163 distinct URL strings under https://hidroelectrica-svc.smartcmobile.com. The nine candidate read routes in mobile_api.py were observed verbatim. Their HTTP methods, headers, payloads, response schemas and live behavior are not validated.

Authentication: the APK includes login and two-factor routes, but generic access_token/refresh_token strings do not establish which authentication protocol is used for customer data. The [official user manual](https://cdn.hidroelectrica.ro/cdn/furnizare/23_09/manual_ihidro_clienti._v23.09.2025.pdf#page=7) describes username/password and optional OTP. Public third-party API specifications were not located. Obtain a supported authentication flow before live implementation; do not bypass CAPTCHA or 2FA, embed app secrets or assume payment tokens apply to customer data.

Implemented: standalone read-route catalog, fixture-only async adapter, rejection of unknown operations, immutable route mapping, explicit failure without transport. No HTTP client, credentials, login, write operation or HA wiring. The original 0.1.0 remains a non-installable development baseline.

Offline verification: python -m unittest discover -s tests -v (7 passed locally). These tests validate dispatch and guards only; they do not validate service behavior or response formats.

Next gate: authorized authentication and verified request/response samples, then parsing and HA coordinator tests with synthetic fixtures. Live account access only after the protocol is established and user authorizes it. No meter submission or payments.
