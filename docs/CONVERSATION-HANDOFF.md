# Arhivă de continuitate — conversația iHidro HA (11–12 decembrie 2026)
Aceasta este o sinteză tehnică a deciziilor și etapelor, nu export literal al mesajelor. Codul și istoricul original rămân în Git. Documentele tehnice existente păstrează dovezile amănunțite.

1. Mirel: „Putem clona integrarea hidroelectrica din home assistent?” Integrarea precedentă dezinstalată pentru că necesită licență. Decizie: alternativă independentă gratuită, fără a ocoli licența proprietară.
2. Audit alternative: cnecrea proprietară, b247 GPL, sarbuandreidaniel MIT. În baza MIT au fost semnalate probleme de CSRF/autocitire, registre și loguri. Indexul estimat nu trebuie transmis implicit. Baza selectată: 1.2.3.
3. User a creat repository privat mirel2505/ihidro-ha după ce instrumentul nu permitea crearea directă. Import în ihidro_ha, 0.1.0, licență upstream, RO/EN. Autentificare și transmitere index blocate intenționat.
4. User a oferit APK-ul iHidro base.apk; audit static: host separat mobil, 163 URL-uri, funcții facturi/consum/producție/tarif/index/contracte/2FA. APK nepublicat; date tehnice și hash în APK-AUDIT.
5. Adaptor read-only cu transport fictiv și dovezi bytecode pentru login/2FA/facturi/consum/POD; rute GET/POST/PUT identificate la nivel generic, nu toate metodele per operațiune.
6. Sesiune abstractă cu stări autentificare și OTP; script sumar HAR cu metadate strict allowlist. S-a propus F12/Network, dar Mirel a precizat că este pe telefon și nu are F12. Nu cere să repete acești pași.
7. Analiză APK pentru câmpuri facturi; parser billing offline, valori brute, lipsă ≠ zero.
8. Parser consum/producție; date pe intervale distincte de index cumulativ. Nu presupune unități.
9. Parser istoric index și perioadă autocitire; toate registrele păstrate, 2.8.0 neconfirmat live; fără transmitere.
10. Referință iHidroGo confirmă flux în două etape. Candidat Python TLS verificat, fără executabil extern; token și contract, dar fără OTP real/persistență/HA wiring. Ultimul commit de cod 436ca3e2d5366f786c1025b878ba3bac60551c3c.
11. User cere backup pentru a migra în alt chat când conversația se umple. Această arhivă și documentele de continuitate sunt rezultatul.

## Mesaj de pornire în chat nou
Continuăm iHidro HA: https://github.com/mirel2505/ihidro-ha .
Citește integral AGENTS.md, PROJECT_MASTER.md, ROADMAP.md, CHANGELOG.md, docs/CONVERSATION-HANDOFF.md și documentația tehnică indicată. Verifică ramura main și ultimul checkpoint. Continuă cu versiunea diagnostic read-only în Home Assistant pentru autentificare inițiată de mine de pe telefon. Nu relua auditul APK fără motiv și nu cere F12. Nu cere parola în chat, nu transmite index, nu declara funcțional fără teste reale. Păstrează toate cerințele, licențele și actualizează GitHub după fiecare etapă.

## Checkpoint 0.1.1 — diagnostic autentificare (2026-12-12)
- Config flow HA experimental, manual, cu e-mail, parolă mascată, UAN și confirmare explicită. Testul se încheie prin mesaj de status (abort intenționat); nu creează config entry, nu activează senzori, nu salvează credențiale/token în integrare, nu pornește polling. Vechile module și surse rămân în Git; runtime-ul anterior este suspendat, nu se activează intrări existente. Nu instala peste o integrare activă fără backup.
- Folosește candidatul mobile_auth.py nemodificat (blob 828d0bba04694f14b784c128cba255ebae293b22). TLS verificat, fără redirecționări. Bootstrap și login diferențiate prin etichete fixe. LOGIN_OK înseamnă doar că a fost primit un contract potrivit și câmpuri de sesiune, nu acces confirmat la facturi/consum. LOGIN_UNVERIFIED nu dovedește parolă greșită; OTP/CAPTCHA nu sunt implementate și nu trebuie dezactivate. Nu se trimit indexuri sau plăți.
- 10/10 teste noi efectiv executate local (Python 3.13, HA/voluptuous simulate, rețea neutilizată), compileall OK. Primul run 9 PASS/1 ERROR din cauza încărcării greșite a modulului de test; corectat și rerulat 10/10. Suita anterioară de 49 nu a fost rerulată integral aici. Runtime HA absent local; fără test live. Nu este release stabil.
- Următoarea acțiune: utilizatorul instalează pachetul diagnostic local, rulează testul o singură dată și comunică doar codul de rezultat, fără credențiale. Vezi docs/DIAGNOSTIC-INSTALL.md. Nu se continuă cu citiri reale înainte de validare și autorizare.

## Checkpoint instalare fără ZIP (2026-12-12)
Utilizatorul solicită instalare directă în HA fără ZIP. Adăugat scripts/install_ha.sh pentru instalare din checkout GitHub privat; instrucțiuni în docs/DIAGNOSTIC-INSTALL.md. Nu modifică codul de autentificare, nu transmite date și nu suprascrie instalarea existentă. HA Control nu oferă acces autorizat la fișiere Python; Terminal & SSH instalat, fără HACS detectat. Nu s-a instalat încă pe HA și nu s-a validat loginul. Versiunea rămâne 0.1.1.

## Checkpoint Marketplace — 2026-12-12
Repository public confirmat prin GitHub. Adăugat hacs.json la rădăcină (name, country RO, homeassistant 2026.11.0, zip_release false) și butonul My Home Assistant marketplace_repository în README. Instalare ca repository personalizat din Marketplace nativ, nu catalog general; conexiunea GitHub poate fi cerută de Marketplace. Config-flow link separat după instalare. Referințe: https://contributors.home-assistant.io/marketplace/guides/catalog/#the-link-to-your-repository și https://contributors.home-assistant.io/marketplace/reference/hacs-json/ . Codul integrării și versiunea 0.1.1 neschimbate; fără test HA runtime, fără release stabil. Următorul pas: utilizatorul instalează și rulează diagnosticul local.
