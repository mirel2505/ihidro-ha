# Plan și checkpoint 0.1.0

- [x] Repository privat și domeniu distinct.
- [x] Import surse MIT cu licență și referință upstream fixată.
- [x] Dezactivare autentificare live și platforme number/button; eliminare metoda de trimitere index din API.
- [ ] Verificarea unui flux autorizat de autentificare iHidro și tratare CAPTCHA/2FA fără ocolire.
- [ ] Redactare loguri și date sensibile; validare stocare credențiale.
- [ ] Teste offline pe răspunsuri fictive, expirare sesiune, separarea contractelor, actualizări și erori parțiale.
- [ ] Validare senzori energie, unități, statistici și disponibilitate.
- [ ] Testare read-only cu contul utilizatorului prin Home Assistant; fără transmitere index.
- [ ] Implementare autocitire explicită, validarea ferestrei și a confirmării de la server; fără fallback la estimări.
- [ ] Facturi PDF, notificări, traduceri, instalare, documentație și release.

Limitări: codul upstream nu a fost validat prin execuție, iar autentificarea este blocată intenționat. Până la teste nu se instalează în producție. Nu se importă workflow-urile și scripturile upstream care pot avea efecte externe.

## Checkpoint 2026-12-12 — mobile session

- Recomputed APK SHA-256: b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Verified 163 distinct service URLs.
- Static DEX traversal identified transport helper r5.a.d (code offset 0x4410a4 / decimal 4460772); literal Authorization at file offset 0x4411fc and distinct branches for four 2FA operation names (0x4411a8–0x4411dc). The helper contains Base64 calls, but the authentication scheme and credential format are not established by that observation. No embedded secrets extracted, stored or used.
- Added provider-independent session state machine, serializing login and OTP operations, explicit session invalidation, no access before authentication. Backend is an interface only; no live HTTP or actual credential storage. No HA wiring.
- Nine offline unittest cases passed locally using the same module and test bodies (local import path adapted to repository layout). No server requests, no meter submissions.
- Version manifest remains 0.1.0; development only. Next gate: validated authorized provider backend and sanitized response schemas. A provider-supported login/session protocol must be established before installing or claiming real connectivity. The new session module is not a replacement for the existing fail-closed auth.py yet.

## Checkpoint — HTTP metadata validation, 2026-12-12

APK SHA-256 independently rechecked. DEX annotation parser Lbn/o;.a maps Ldn/f; to GET (offset 0x1a0686), Ldn/o; to POST (0x1a06e8), Ldn/p; to PUT (0x1a070a). Transport interface Ljk/a; contains these annotation types. Five previously recorded call sites invoke r5.a.f, which delegates to r5.a.h. This confirms supported HTTP verbs, not the exact verb or complete authorized request for each operation.

Added an offline HAR metadata minimizer, `scripts/inspect_har.py`, and five locally passing synthetic tests (`python -m unittest discover -s scripts -p 'test_inspect_har.py' -v`). Only predefined operation labels, allowlisted HTTP method, integer status and allowlisted response MIME type leave the script. It does not output bodies, headers, raw URLs, query strings or cookies. It makes no network requests.

Use only a HAR produced legitimately from one's own account with normal authentication. Never upload the original HAR or commit it to GitHub. Run locally: `python scripts/inspect_har.py local.har > summary.json`. Share only the reviewed summary. A browser capture establishes portal behavior, not mobile API behavior; the summary alone does not establish authentication or payload schemas. Do not circumvent TLS pinning, CAPTCHA or 2FA. Prefer provider-supported API access where available.

Remaining blocker: authorized request/response contract and authentication mechanism, not additional simulated session scaffolding. No live requests performed. No installable release; manifest stays 0.1.0.

## Checkpoint 2026-12-12 — billing parser evidence

Rechecked mounted base.apk (13,112,412 bytes), SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Parsed DEX field and method tables and walked actual instructions. 163 distinct service URLs confirmed. Billing decoder Ln8/b;.I, code_item 0x3cd474, called by Lud/a;.l at 0x47924c. It constructs JSONObject from an input string. Direct optString calls follow keys invoicenumber (0x3cd4be), billamount (0x3cd4d6), duedate (0x3cd4ee), rembalance (0x3cd506). Table1 literal at 0x3cd484; nested JSONArray constructed at 0x3cd542 from a getString result. Row keys Status and Message at 0x3cd560/0x3cd578; LastPaymentDate, LastPaymentAmount and BillingDate at 0x3cd718/0x3cd748/0x3cd796. LastPaymentAmount is read with optDouble. Do not equate static decoder structure with confirmed server response envelope or status semantics.

Transport annotation mapping independently reproduced: Ljk/a;.a,h,j POST; b,e,g PUT; c GET. Selected route call sites go through r5.a.f then r5.a.h; no operation-specific verb asserted. Correction: r5.a.d code_item is 0x4410e4 in this APK, not 0x4410a4 recorded previously.

Added independent exploratory parser mobile_billing.py based on observed field names, accepting text fields and Table1 array/string, preserving raw values and never converting missing values to zero or inferring status success. The detail-row grouping is provisional. Seven synthetic unit tests executed locally with Python unittest, all passing. Not connected to HA sensors or HTTP. Currency, numeric/date format, status codes, response envelope and endpoint association still require real authorized examples. Auth remains disabled; no network or account access. No installable release. APK and proprietary code not committed.

## Checkpoint 2026-12-12 — usage parser

Locally rechecked APK SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Parsed DEX class data and instruction widths. Ljm/d;.H code_item 0x351890 reads objUsageGenerationResultSetOne (0x351b72) and objUsageGenerationResultSetTwo (0x351c30) with JSONObject.optString, then JSONArray constructors. Second set rows read Month (0x351c96), Year (0x351cac), UsageDate (0x351cc2), IsAMI (0x351cd8), UsageValue (0x351d0e), DemandValue (0x351d3a), Hourly (0x351d54), GenerationDate (0x351df2), GenerationValue (0x351e0c), all via optString. First set references FromDate and ToDate (0x351b86/0x351b8a). Third set name at 0x351fdc. Ln8/b;.A code_item 0x3cf548 separately reads UsageDate and TotalUsages (0x3cf576/0x3cf5a2); not conflated with second-set rows.

Added independent mobile_usage.py and seven local unittest cases, all passed. Tested source blob SHA 9d6cd79c671ccc4d82b0a3595c34e8ff06a6fc32 and tests blob eaa2b8bd1c84d8a9ed839c5e3c1ca7837bcd88ab. Parser preserves raw strings and order; null and zero distinct; no aggregation, no inference of units, time resolution, dates, status or cumulative counter behavior. Provisional strict schema accepts strings only for the selected fields, unlike Android optString coercion; must validate against authorized samples. No live HTTP or HA wiring. No APK code or credentials committed. Auth gate unchanged; no release.

## Checkpoint 2026-12-12 — meter history and reading window

Recomputed APK SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. Actual DEX instruction traversal: Lx7/b;.G at code_item 0x4d8290 iterates JSONArray rows; POD (0x4d82f0), CounterSeries (0x4d8306), RegisterDescription (0x4d8318), Registers (0x4d832a), ReadingType (0x4d833c), Date (0x4d834e) read via optString; Index (0x4d8362) via optInt. dd/MM/yyyy literal at 0x4d8380. Window parser Landroid/support/v4/media/session/a;.E at 0x126368 references OpeningDate (0x12638e), ClosingDate (0x126392), NextMonthOpeningDate (0x1263a0), NextMonthClosingDate (0x1263b0), Is_Window_Open (0x1263c0). Route references verified in Lak/e;.o (0x11e33c) and Lwj/d0;.h0 (0x4c8ca0). Register 1.8.0 found in Lwj/r0;.onViewCreated at 0x4d1b76; also 1.8.0_P, 1.8.1, 1.8.2, 5.8.0, 6.8.0. No literal 2.8.0 found in this method; generic parser accepts it without claiming provider support.

Added mobile_meter.py and tests/test_mobile_meter.py. Seven local unittest cases passed; tested blob SHAs 8e187d939379357ab3d93f964c80a705854c25ed and fa8b5d76ae46a69c7233587a7daadfbbac104be5. Parser preserves all register identities and raw values, distinguishes missing index from zero, does not aggregate, infer units, or authorize submissions based on a server flag. Window fields and history array are provisional inner payload shapes, not a confirmed live response envelope. Synthetic examples are not real dates/values from user account. No network, no HA wiring, no writes. Authentication remains unresolved. The remaining priority is an authorized, validated login and live read contract rather than additional speculative parser modules. No installable release.

## Checkpoint 2026-12-12 — native login candidate

APK independently re-read: SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. LoginActivity.F code_item 0x2857a0 references UserId, Deviceid, LanguageCode, SessionCode, TFADeviceid and ValidateUserLogin. Shared r5.a.d code_item 0x4410e4 references Basic/Authorization and prelogin token names. Independent protocol evidence: [b247/iHidroGo main.go](https://github.com/b247/iHidroGo/blob/main/main.go#L241-L307) (inspected blob 5af6257058ded1188b49cee694c6ee074339758c): two POST steps with server-issued bootstrap values, result.Data envelope, contract matching, session token. GPL-3.0 reference only; no source transplanted. Its implementation disables TLS verification, and the related HA integration passes account credentials via process arguments; neither approach is adopted here.

Added independent aiohttp mobile_auth.py candidate: verified TLS, no redirects, 30-second per-request timeout, no external process or embedded secrets, generic errors and credential fields omitted from repr. Seven synthetic local unittest cases passed; exact tested source and test blob IDs 828d0bba04694f14b784c128cba255ebae293b22 and 72d9e73a53c315a4d00f95f49db37329bd4496df. This is a standalone diagnostic login candidate, not wired to Home Assistant. It intentionally closes the HTTP session after login; persistence, cookies and subsequent authorized reads are not implemented. Device metadata intentionally omitted rather than impersonating official mobile app; server acceptance unknown. Server response semantics and challenge handling not fully verified, OTP unsupported, no real requests. No credentials entered or stored. Next: a local HA configuration test flow, with explicit account-owner initiation, verified TLS, no raw response logging or write operations. Do not mark the real login as working before successful live validation. Manifest remains 0.1.0.

## Checkpoint 0.1.1 — diagnostic autentificare (2026-12-12)
- Config flow HA experimental, manual, cu e-mail, parolă mascată, UAN și confirmare explicită. Testul se încheie prin mesaj de status (abort intenționat); nu creează config entry, nu activează senzori, nu salvează credențiale/token în integrare, nu pornește polling. Vechile module și surse rămân în Git; runtime-ul anterior este suspendat, nu se activează intrări existente. Nu instala peste o integrare activă fără backup.
- Folosește candidatul mobile_auth.py nemodificat (blob 828d0bba04694f14b784c128cba255ebae293b22). TLS verificat, fără redirecționări. Bootstrap și login diferențiate prin etichete fixe. LOGIN_OK înseamnă doar că a fost primit un contract potrivit și câmpuri de sesiune, nu acces confirmat la facturi/consum. LOGIN_UNVERIFIED nu dovedește parolă greșită; OTP/CAPTCHA nu sunt implementate și nu trebuie dezactivate. Nu se trimit indexuri sau plăți.
- 10/10 teste noi efectiv executate local (Python 3.13, HA/voluptuous simulate, rețea neutilizată), compileall OK. Primul run 9 PASS/1 ERROR din cauza încărcării greșite a modulului de test; corectat și rerulat 10/10. Suita anterioară de 49 nu a fost rerulată integral aici. Runtime HA absent local; fără test live. Nu este release stabil.
- Următoarea acțiune: utilizatorul instalează pachetul diagnostic local, rulează testul o singură dată și comunică doar codul de rezultat, fără credențiale. Vezi docs/DIAGNOSTIC-INSTALL.md. Nu se continuă cu citiri reale înainte de validare și autorizare.

## Checkpoint instalare fără ZIP (2026-12-12)
Utilizatorul solicită instalare directă în HA fără ZIP. Adăugat scripts/install_ha.sh pentru instalare din checkout GitHub privat; instrucțiuni în docs/DIAGNOSTIC-INSTALL.md. Nu modifică codul de autentificare, nu transmite date și nu suprascrie instalarea existentă. HA Control nu oferă acces autorizat la fișiere Python; Terminal & SSH instalat, fără HACS detectat. Nu s-a instalat încă pe HA și nu s-a validat loginul. Versiunea rămâne 0.1.1.

## Checkpoint Marketplace — 2026-12-12
Repository public confirmat prin GitHub. Adăugat hacs.json la rădăcină (name, country RO, homeassistant 2026.11.0, zip_release false) și butonul My Home Assistant marketplace_repository în README. Instalare ca repository personalizat din Marketplace nativ, nu catalog general; conexiunea GitHub poate fi cerută de Marketplace. Config-flow link separat după instalare. Referințe: https://contributors.home-assistant.io/marketplace/guides/catalog/#the-link-to-your-repository și https://contributors.home-assistant.io/marketplace/reference/hacs-json/ . Codul integrării și versiunea 0.1.1 neschimbate; fără test HA runtime, fără release stabil. Următorul pas: utilizatorul instalează și rulează diagnosticul local.
