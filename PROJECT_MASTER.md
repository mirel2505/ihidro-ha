# iHidro HA — PROJECT MASTER
Data checkpoint: 2026-12-12. Versiune manifest: 0.1.1 (diagnostic experimental, NU pentru producție).
Repository public: https://github.com/mirel2505/ihidro-ha ; ramura main.
Ultimul commit de cod înainte de backup: 436ca3e2d5366f786c1025b878ba3bac60551c3c.

## Origine, scop și decizii
Mirel a dezinstalat integrarea Hidroelectrica existentă deoarece necesită licență. Construim o alternativă neoficială, independentă și gratuită, fără abonamente, chei de activare proprii ori servere intermediare. Nu se modifică/ocolește licența integrării proprietare. Domeniu HA: ihidro_ha, nume iHidro HA, versiune stabilă țintă 1.0.0. Repository public din 12 decembrie 2026, release stabil după validare; păstrăm MIT și copyright upstream. UI RO/EN, instalare și actualizare simplificate. Utilizatorul lucrează de pe telefon, nu are F12/DevTools desktop; testarea trebuie posibilă prin HA, fără a solicita parola în chat. Nu depinde de Termic Hub, HA Control sau alte proiecte personale.

## Funcționalități urmărite
- Autentificare directă, reautentificare, CAPTCHA/OTP/2FA respectate; mai multe contracte și locuri de consum.
- Sold curent, facturi restante și curente, scadențe, istoric facturi/plăți, descărcare PDF.
- Consum lunar/anual, producție/injecție prosumatori, tarif și preț efectiv lei/kWh (definiție și calcul validate), estimare factură distinctă de datele oficiale.
- Istoric indexuri, registre, perioadă autocitire, transmitere explicit confirmată și verificată; niciodată index estimat trimis implicit.
- Senzori HA, Energy Dashboard, grafice, notificări/alerte, interfață proprie, limbi RO/EN.
Acestea sunt cerințe/obiective, nu funcții deja validate.

## Proveniență și referințe
- Bază MIT: sarbuandreidaniel/hidroelectrica, 1.2.3, commit 52a8ea6b66f00d4ba7e614f1211a21a6e8961a62. LICENSE.upstream păstrează licența Andrei Sarbu. Integrarea proprietară cnecrea/hidroelectrica nu se copiază.
- b247/iHidroHA și b247/iHidroGo GPL-3.0: referințe de protocol, fără transplant de cod în proiectul MIT. iHidroGo main.go blob 5af6257058ded1188b49cee694c6ee074339758c. Probleme identificate: TLS neverificat în Go și credențiale în argumente proces în HA. Nu le reproducem.
- APK transmis în chat: base.apk, com.sew.hidroelectrica, versionName 1.20, versionCode 48, minSdk 28, targetSdk 36, 13.112.412 bytes, SHA-256 b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1. 163 URL-uri distincte sub hostul mobil conform auditului static; semnătura/proveniența nu sunt validate independent. APK-ul și codul proprietar nu sunt în GitHub. Dacă o nouă analiză binară este indispensabilă, utilizatorul poate reatașa fișierul.
- Portal: https://ihidro.ro/portal/ ; host mobil: https://hidroelectrica-svc.smartcmobile.com . Nu s-a găsit specificație publică pentru clienți terți. Manualul oficial descrie autentificare și OTP, nu contract API.
- Detalii tehnice (DEX offsets, nume rute/câmpuri, limitări, SHA-uri blob și corecții) păstrate integral în docs/APK-AUDIT.md, docs/MOBILE-API.md, docs/MOBILE-PROTOCOL-EVIDENCE.md și docs/DEVELOPMENT.md. Documentele mai vechi sunt istorice; această stare și codul actual au prioritate.

## Stare reală a codului
- Baza portalului MIT: __init__, config_flow, api, auth, coordinator, sensor, traduceri. Platforma activă declarată: sensor; auth.py fail-closed, number/button și transmiterea indexului eliminate. Nu este conectată la clientul mobil.
- mobile_api.py: nouă rute candidate de citire (factură, PDF, istoric, restante, consum, tarif, istoric index, fereastră, POD). Adaptor fixture-only; fără HTTP live.
- mobile_session.py: mașină de stări login/OTP/sesiune, backend abstract; nu constituie implementare 2FA reală.
- scripts/inspect_har.py: sumar strict de metadate HAR, fără export de corpuri/antete/query/cred. Nu este necesar F12 pentru etapa următoare; nu solicita HAR brut.
- mobile_billing.py: invoicenumber, billamount, duedate, rembalance, Table1, Status, LastPaymentAmount, LastPaymentDate, BillingDate. Păstrează valori brute și lipsă distinctă de zero. Envelope, tipuri, monedă și coduri de stare nevalidate live.
- mobile_usage.py: objUsageGenerationResultSetOne/Two, FromDate/ToDate, Month/Year, UsageDate/Value, GenerationDate/Value, DemandValue, Hourly, IsAMI. TotalUsages observat separat; fără agregare sau inferență unități. GetUsageGeneration și GetUsageGenerationNew identificate.
- mobile_meter.py: POD, CounterSeries, RegisterDescription, Registers, Index, ReadingType, Date; OpeningDate, ClosingDate, NextMonthOpeningDate, NextMonthClosingDate, Is_Window_Open. 1.8.0 confirmat static; 2.8.0 acceptat generic/test sintetic, nu confirmat live. Fără autorizare transmitere pe baza flagului brut.
- mobile_auth.py: client experimental aiohttp, flux POST bootstrap/login cu date de sesiune emise de server, HTTPS verificat, redirect dezactivat, timeout total 30 sec, fără secrete în repr. Selectează contractul și tokenul. Nu gestionează OTP real, nu persistă sesiunea (închide HTTP după login), nu este conectat la HA, nu are citire live. Parametrii omisi intenționat (metadata dispozitiv); acceptarea de server necunoscută. Nu confunda identificarea protocolului cu login reușit.
- Version manifest 0.1.0; fără release sau pachet validat. Nu s-au efectuat cereri live, autentificare cu cont real, plăți sau transmitere index, conform jurnalului existent.

## Teste
Istoric raportat: mobile_api 7, mobile_session 9, inspect_har 5, mobile_billing 7, mobile_usage 7, mobile_meter 7, mobile_auth 7 = 49 cazuri offline raportate. Nu sunt 49 teste live sau HA end-to-end. La backup nu s-a rerulat suita. Reexecută din checkout înainte de următorul checkpoint; raportează doar rezultate efectiv observate. Comenzi: python -m unittest discover -s tests -v ; python -m unittest discover -s scripts -p 'test_inspect_har.py' -v (aiohttp necesar).

## Următorul pas prioritar
Construiește o versiune diagnostic read-only cu config flow HA pentru test inițiat de utilizator de pe telefon. Înainte de conectare, verifică codul, schema login și gestionarea provocărilor; nu ocoli 2FA/CAPTCHA, nu imita aplicația pentru a eluda restricții. Autentificarea reală și protocolul acceptat de furnizor rămân porți de validare. Introducerea parolei și codului doar local în HA, niciodată în chat/GitHub/log. Rezultate diagnostice sanitizate, fără corpuri brute, credențiale, identificatori sau token. Dacă login refuzat, raportează cauza confirmabilă și opțiunile autorizate, nu inventa succes. Nu publica stabil înainte de citire reală, teste HA și audit securitate. Vezi ROADMAP.md.

## Checkpoint 0.1.1 — diagnostic autentificare (2026-12-12)
- Config flow HA experimental, manual, cu e-mail, parolă mascată, UAN și confirmare explicită. Testul se încheie prin mesaj de status (abort intenționat); nu creează config entry, nu activează senzori, nu salvează credențiale/token în integrare, nu pornește polling. Vechile module și surse rămân în Git; runtime-ul anterior este suspendat, nu se activează intrări existente. Nu instala peste o integrare activă fără backup.
- Folosește candidatul mobile_auth.py nemodificat (blob 828d0bba04694f14b784c128cba255ebae293b22). TLS verificat, fără redirecționări. Bootstrap și login diferențiate prin etichete fixe. LOGIN_OK înseamnă doar că a fost primit un contract potrivit și câmpuri de sesiune, nu acces confirmat la facturi/consum. LOGIN_UNVERIFIED nu dovedește parolă greșită; OTP/CAPTCHA nu sunt implementate și nu trebuie dezactivate. Nu se trimit indexuri sau plăți.
- 10/10 teste noi efectiv executate local (Python 3.13, HA/voluptuous simulate, rețea neutilizată), compileall OK. Primul run 9 PASS/1 ERROR din cauza încărcării greșite a modulului de test; corectat și rerulat 10/10. Suita anterioară de 49 nu a fost rerulată integral aici. Runtime HA absent local; fără test live. Nu este release stabil.
- Următoarea acțiune: utilizatorul instalează pachetul diagnostic local, rulează testul o singură dată și comunică doar codul de rezultat, fără credențiale. Vezi docs/DIAGNOSTIC-INSTALL.md. Nu se continuă cu citiri reale înainte de validare și autorizare.

## Checkpoint instalare fără ZIP (2026-12-12)
Utilizatorul solicită instalare directă în HA fără ZIP. Adăugat scripts/install_ha.sh pentru instalare din checkout GitHub privat; instrucțiuni în docs/DIAGNOSTIC-INSTALL.md. Nu modifică codul de autentificare, nu transmite date și nu suprascrie instalarea existentă. HA Control nu oferă acces autorizat la fișiere Python; Terminal & SSH instalat, fără HACS detectat. Nu s-a instalat încă pe HA și nu s-a validat loginul. Versiunea rămâne 0.1.1.

## Checkpoint Marketplace — 2026-12-12
Repository public confirmat prin GitHub. Adăugat hacs.json la rădăcină (name, country RO, homeassistant 2026.11.0, zip_release false) și butonul My Home Assistant marketplace_repository în README. Instalare ca repository personalizat din Marketplace nativ, nu catalog general; conexiunea GitHub poate fi cerută de Marketplace. Config-flow link separat după instalare. Referințe: https://contributors.home-assistant.io/marketplace/guides/catalog/#the-link-to-your-repository și https://contributors.home-assistant.io/marketplace/reference/hacs-json/ . Codul integrării și versiunea 0.1.1 neschimbate; fără test HA runtime, fără release stabil. Următorul pas: utilizatorul instalează și rulează diagnosticul local.
