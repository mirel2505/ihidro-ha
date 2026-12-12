# Instrucțiuni de continuitate iHidro HA
1. Citește PROJECT_MASTER.md, ROADMAP.md, CHANGELOG.md, docs/CONVERSATION-HANDOFF.md, README.md, docs/DEVELOPMENT.md, docs/APK-AUDIT.md, docs/MOBILE-API.md, docs/MOBILE-PROTOCOL-EVIDENCE.md și codul/testele relevante. Verifică HEAD real și eventualele modificări noi.
2. Continuă checkpointul, nu relua analiza statică deja documentată decât pentru o lacună concretă. Prioritatea este autentificarea reală și fluxul de diagnostic HA de pe telefon; nu produce module simulate fără utilitate directă.
3. Păstrează domeniul ihidro_ha, MIT și atribuirea upstream; nu modifica alte proiecte. Nu copia cod proprietar ori GPL în baza MIT. Nu stoca APK-ul, credențiale, OTP, tokenuri, cookie-uri, identificatori de client, HAR brut sau date personale în GitHub.
4. Folosește HTTPS cu verificare TLS, tratează 2FA și CAPTCHA legitim, fără eludare. Nu efectua scrieri către iHidro, plăți, trimitere index sau acces live fără autorizare și validări. În prima etapă doar citire.
5. Nu declara implementare testată dacă ai doar cod sau teste fictive. Diferențiază static, offline, HA runtime, live. Nu promite muncă în fundal. Nu cere aprobări repetitive pentru pași tehnici obișnuiți; cere intervenția utilizatorului numai pentru acces/decizii esențiale.
6. După fiecare etapă verifică testele efectiv rulate și commitul, actualizează PROJECT_MASTER.md, ROADMAP.md, CHANGELOG.md și documentația tehnică/handoff. Nu elimina cerințele aprobate.

7. Cerință explicită 12 decembrie: interfața și textele integrării exclusiv în limba română, fallback englezesc tot în română. Autentificare cu nume de utilizator și parolă, fără UAN manual; detectare automată contracte. Păstrează cerințele la versiunile următoare.
