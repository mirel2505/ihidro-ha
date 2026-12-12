# CHANGELOG — checkpoint 0.1.0

Istoric real Git verificat la backup (UTC). Toate intrările până aici sunt de dezvoltare, nu release-uri stabile.

- 2026-12-12T06:31:03Z — [436ca3e](https://github.com/mirel2505/ihidro-ha/commit/436ca3e2d5366f786c1025b878ba3bac60551c3c) — Add native TLS-verified mobile login candidate and offline tests
- 2026-12-12T06:25:15Z — [132ef4d](https://github.com/mirel2505/ihidro-ha/commit/132ef4db67137085e790c41f3c6f9c9def65b9f5) — Add meter history and reading window parsers with offline tests
- 2026-12-12T06:21:24Z — [3044e2d](https://github.com/mirel2505/ihidro-ha/commit/3044e2d334c10bf7db24d9dbacb5e9e1243f77b8) — Add observed mobile usage parser and verified offline tests
- 2026-12-12T06:18:04Z — [5eae366](https://github.com/mirel2505/ihidro-ha/commit/5eae366056c18b08688f2b5e5cad9b5c1c90e27f) — Decode observed billing payload fields and add seven offline tests
- 2026-12-12T06:10:31Z — [6eeb27b](https://github.com/mirel2505/ihidro-ha/commit/6eeb27b9534b925b340f4cdc43c517e10e47e5e9) — Add privacy-preserving HTTP evidence tool and verified DEX verb mapping
- 2026-12-12T06:02:09Z — [fb1ffa3](https://github.com/mirel2505/ihidro-ha/commit/fb1ffa3f48ab9cfa67b83ce61d8d191703387b1d) — Add offline mobile session state machine and OTP transition tests
- 2026-12-11T21:47:12Z — [fd56e69](https://github.com/mirel2505/ihidro-ha/commit/fd56e69359719b19122c29115eb53a0edd99294f) — Record verified DEX call sites and remaining mobile protocol validation gates
- 2026-12-11T21:44:14Z — [1bbba41](https://github.com/mirel2505/ihidro-ha/commit/1bbba4199599652416c409ac62ecb2b943a1a43f) — Add fixture-only mobile API read adapter and seven offline tests
- 2026-12-11T21:41:36Z — [71ad2b5](https://github.com/mirel2505/ihidro-ha/commit/71ad2b53ef214c54e412b766ef5fa8241fba26fd) — Document static iHidro Android APK findings and mobile API validation plan
- 2026-12-11T21:38:08Z — [2308de6](https://github.com/mirel2505/ihidro-ha/commit/2308de69f2d34256d230664e4571ab4807907709) — Initialize iHidro HA 0.1.0 development baseline with upstream MIT attribution and fail-closed auth
- 2026-12-11T21:36:25Z — [c90edd5](https://github.com/mirel2505/ihidro-ha/commit/c90edd5819fb2e0a03ee035d936f52e4ef6f3019) — Initial commit

## Backup 2026-12-12
Documente de continuitate; fără modificare a codului, fără rerulare teste.

## Checkpoint 0.1.1 — diagnostic autentificare (2026-12-12)
- Config flow HA experimental, manual, cu e-mail, parolă mascată, UAN și confirmare explicită. Testul se încheie prin mesaj de status (abort intenționat); nu creează config entry, nu activează senzori, nu salvează credențiale/token în integrare, nu pornește polling. Vechile module și surse rămân în Git; runtime-ul anterior este suspendat, nu se activează intrări existente. Nu instala peste o integrare activă fără backup.
- Folosește candidatul mobile_auth.py nemodificat (blob 828d0bba04694f14b784c128cba255ebae293b22). TLS verificat, fără redirecționări. Bootstrap și login diferențiate prin etichete fixe. LOGIN_OK înseamnă doar că a fost primit un contract potrivit și câmpuri de sesiune, nu acces confirmat la facturi/consum. LOGIN_UNVERIFIED nu dovedește parolă greșită; OTP/CAPTCHA nu sunt implementate și nu trebuie dezactivate. Nu se trimit indexuri sau plăți.
- 10/10 teste noi efectiv executate local (Python 3.13, HA/voluptuous simulate, rețea neutilizată), compileall OK. Primul run 9 PASS/1 ERROR din cauza încărcării greșite a modulului de test; corectat și rerulat 10/10. Suita anterioară de 49 nu a fost rerulată integral aici. Runtime HA absent local; fără test live. Nu este release stabil.
- Următoarea acțiune: utilizatorul instalează pachetul diagnostic local, rulează testul o singură dată și comunică doar codul de rezultat, fără credențiale. Vezi docs/DIAGNOSTIC-INSTALL.md. Nu se continuă cu citiri reale înainte de validare și autorizare.

## Checkpoint instalare fără ZIP (2026-12-12)
Utilizatorul solicită instalare directă în HA fără ZIP. Adăugat scripts/install_ha.sh pentru instalare din checkout GitHub privat; instrucțiuni în docs/DIAGNOSTIC-INSTALL.md. Nu modifică codul de autentificare, nu transmite date și nu suprascrie instalarea existentă. HA Control nu oferă acces autorizat la fișiere Python; Terminal & SSH instalat, fără HACS detectat. Nu s-a instalat încă pe HA și nu s-a validat loginul. Versiunea rămâne 0.1.1.

## Checkpoint Marketplace — 2026-12-12
Repository public confirmat prin GitHub. Adăugat hacs.json la rădăcină (name, country RO, homeassistant 2026.11.0, zip_release false) și butonul My Home Assistant marketplace_repository în README. Instalare ca repository personalizat din Marketplace nativ, nu catalog general; conexiunea GitHub poate fi cerută de Marketplace. Config-flow link separat după instalare. Referințe: https://contributors.home-assistant.io/marketplace/guides/catalog/#the-link-to-your-repository și https://contributors.home-assistant.io/marketplace/reference/hacs-json/ . Codul integrării și versiunea 0.1.1 neschimbate; fără test HA runtime, fără release stabil. Următorul pas: utilizatorul instalează și rulează diagnosticul local.
