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
