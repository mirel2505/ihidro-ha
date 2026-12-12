# iHidro HA

Integrare neoficială, gratuită, pentru Home Assistant și portalul iHidro.

**0.1.0 — bază de dezvoltare, NU este o versiune instalabilă pentru utilizare reală.**

Domeniu: `ihidro_ha`. Versiunea inițială importă componentele de citire și parsare. Autentificarea reală și transmiterea indexului sunt dezactivate până la validarea fluxului autorizat, inclusiv CAPTCHA/2FA dacă sunt solicitate. Nu introduce credențiale în GitHub sau în loguri.

## Obiective

- Sold, facturi, consum, indexuri și mai multe contracte.
- Senzori Home Assistant și Energy Dashboard, cu verificarea semanticii statisticilor.
- Autocitire numai cu valori confirmate explicit și răspuns de succes verificat.
- Fără cheie proprie de activare sau server intermediar.

## Proveniență și licență

Bază: [sarbuandreidaniel/hidroelectrica](https://github.com/sarbuandreidaniel/hidroelectrica/tree/52a8ea6b66f00d4ba7e614f1211a21a6e8961a62), versiunea 1.2.3. Copyright (c) 2026 Andrei Sarbu. Licența MIT originală integrală este în `LICENSE.upstream`; licența proiectului este în `LICENSE`.

Nu este afiliată Hidroelectrica S.A. Nu există validare live sau release public în acest stadiu.

## Continuitate proiect

Punct de intrare: [PROJECT_MASTER.md](PROJECT_MASTER.md). Pentru migrare în alt chat: [CONVERSATION-HANDOFF.md](docs/CONVERSATION-HANDOFF.md), [AGENTS.md](AGENTS.md), [ROADMAP.md](ROADMAP.md), [CHANGELOG.md](CHANGELOG.md).
