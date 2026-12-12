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
