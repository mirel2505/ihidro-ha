# Roadmap — iHidro HA
- [x] Audit preliminar, repository privat, domeniu și licență.
- [x] Import bază MIT și separare platforme cu risc.
- [x] Audit static APK, inventar rute și dovezi DEX.
- [x] Adaptor, sesiune abstractă și parsere experimentale (offline).
- [x] Candidat Python pentru login (offline, fără HA/live).
- [x] Config flow diagnostic implementat și 10 teste simulate trecute.
- [ ] **Prioritate:** instalare diagnostic 0.1.1 în HA și test live inițiat de utilizator; validare compatibilitate runtime și securitate.
- [ ] Validare login real și 2FA/OTP autorizat, sesiune/cookie/expirare, reautentificare, contracte multiple și protocol de citire.
- [ ] Validare scheme facturi, consum, producție, tarif, indexuri și ferestre, PDF; separarea contractelor și tratarea erorilor, limitare polling.
- [ ] Integrare senzori HA, unități/date/stări, statistici și Energy Dashboard fără dublă contabilizare.
- [ ] Autocitire cu valori explicite, verificare fereastră/registre, confirmare server; fără transmitere estimări sau automatizare implicită.
- [ ] UI RO/EN, dashboard, istoric, alerte, estimări distincte de facturi oficiale, documentație și instalare/actualizări.
- [ ] Teste HA runtime + live read-only, audit securitate, beta și stabil 1.0.0; publicare surse după validare.

## Checkpoint instalare fără ZIP (2026-12-12)
Utilizatorul solicită instalare directă în HA fără ZIP. Adăugat scripts/install_ha.sh pentru instalare din checkout GitHub privat; instrucțiuni în docs/DIAGNOSTIC-INSTALL.md. Nu modifică codul de autentificare, nu transmite date și nu suprascrie instalarea existentă. HA Control nu oferă acces autorizat la fișiere Python; Terminal & SSH instalat, fără HACS detectat. Nu s-a instalat încă pe HA și nu s-a validat loginul. Versiunea rămâne 0.1.1.
