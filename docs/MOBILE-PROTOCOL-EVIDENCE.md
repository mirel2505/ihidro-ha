# Mobile protocol evidence — 2026-12-11

Artifact: base.apk, SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Recomputed locally. Single classes.dex (6,728,404 bytes), 163 distinct URL strings under the mobile service host.

Method: local parsing of DEX string/type/method tables and class data; instruction-width traversal of selected method bodies to verify const-string and invoke references. No APK execution, server requests, account access, secret extraction or bypass.

## Verified static call sites

| Operation | DEX method | File byte offset of route reference |
|---|---|---|
| Login | com.sew.scm.module.login.view.LoginActivity.F | 0x285a86 |
| 2FA status | ie.e.i0 | 0x32fd8a |
| Current bill | ud.d.m | 0x47bc7e |
| Consumption/generation | ak.e.i | 0x11df4c |
| Meter POD lookup | ak.e.e | 0x11d9e2 |

All five selected method bodies invoke the same obfuscated transport helper r5.a.f. Login and 2FA are distinct code paths. Current bill construction contains a parameter map with language, account identifiers and PDF flag; usage construction includes dates, account identifiers, usage mode and meter information. The usage code has references to both legacy and new usage endpoint names. These are static observations, not a validated API contract.

## Remaining blockers

- HTTP verb, serialization, authorization headers and session lifecycle are not fully established.
- The response schema, challenge handling and validity of third-party use are unverified.
- Public iHidro documentation explains user login and optional OTP, but is not a third-party API specification.
- Need a supported authentication mechanism and authorized, sanitized request/response samples. Never include credentials, cookies, OTPs, tokens, customer identifiers or app secrets in the repository. Do not circumvent CAPTCHA or 2FA.
- Existing fixture-only mobile adapter and fail-closed authentication remain unchanged. No claim of live functionality or readiness for installation.
