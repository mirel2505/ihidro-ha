# Audit APK iHidro — analiză statică

## Artefact analizat
- Fișier: base.apk, transmis de utilizator.
- SHA-256: b49bfa3f9a4bee0a849fb6e77239999db0eabbe99f7f08e92b904212aefe70b1
- Manifest: com.sew.hidroelectrica; versionName 1.20; versionCode 48; minSdk 28; targetSdk 36.
- APK de bază cu split-uri declarate. Semnătura și proveniența oficială nu au fost validate independent.
- Metodă: citire ZIP, manifest Android binar și tabelul de stringuri classes.dex. Nu s-a executat aplicația și nu s-au efectuat cereri de rețea.

## Rezultate
Există 163 URL-uri distincte în tabelul DEX sub hostul https://hidroelectrica-svc.smartcmobile.com, alături de portalul https://ihidro.ro/portal/. Prezența lor nu dovedește că toate sunt active sau autorizate pentru un client terț.

Categorii relevante pentru integrare: autentificare și 2FA, factură curentă și PDF, facturi restante și istoric, consum/producție, indexuri și fereastră de autocitire, tarif, contracte și notificări. Există și referințe generice la tokenuri, dar nu confirmă protocolul de autentificare iHidro.

## Următorii pași
1. Verificarea unui flux de autentificare autorizat pentru client terț, inclusiv 2FA dacă este necesar; nu se ocolesc controalele de acces.
2. Confirmarea protocolului, schemei cererilor și răspunsurilor prin documentație sau teste autorizate cu date proprii.
3. Implementarea independentă a unui client Python cu acces read-only inițial.
4. Teste offline pe date fictive, apoi validare live numai cu acordul utilizatorului.
5. Autocitirea rămâne dezactivată până la validarea datelor și confirmării serverului.

APK-ul și codul său nu sunt copiate în repository. Nu se includ parole, chei sau date de cont. Versiunea 0.1.0 rămâne nefuncțională pentru autentificare live până la validare.
