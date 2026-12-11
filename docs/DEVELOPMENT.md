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
