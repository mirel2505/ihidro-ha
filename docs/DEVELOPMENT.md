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
