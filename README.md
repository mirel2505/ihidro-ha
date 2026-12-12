# iHidro HA

Integrare neoficială, gratuită, pentru Home Assistant și portalul iHidro.

**0.1.5 — diagnostic experimental de autentificare; NU integrare de producție.**

Domeniu: `ihidro_ha`. Versiunea inițială importă componentele de citire și parsare. Testul de autentificare manual este disponibil experimental; transmiterea indexului și runtime-ul senzorilor sunt dezactivate. Nu introduce credențiale în GitHub sau în loguri.

## Instalare directă în Home Assistant

[![Instalează iHidro HA din Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mirel2505&repository=ihidro-ha&category=integration)

Home Assistant 2026.11 sau mai nou: apasă butonul, confirmă adăugarea repository-ului personalizat și selectează **Install**. Dacă Marketplace cere conectarea la GitHub, urmează autentificarea din Home Assistant. Nu este necesar HACS separat, Terminal sau descărcarea manuală a unui ZIP.

După instalare, deschide configurarea diagnosticului:

[![Configurează iHidro HA](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=ihidro_ha)

**Atenție:** 0.1.5 este exclusiv diagnostic experimental, fără senzori sau transmitere index. Instalarea și autentificarea live nu au fost validate. Repository-ul nu este încă inclus în catalogul general Marketplace.

## Obiective

- Sold, facturi, consum, indexuri și mai multe contracte.
- Senzori Home Assistant și Energy Dashboard, cu verificarea semanticii statisticilor.
- Autocitire numai cu valori confirmate explicit și răspuns de succes verificat.
- Fără cheie proprie de activare sau server intermediar.

## Proveniență și licență

Bază: [sarbuandreidaniel/hidroelectrica](https://github.com/sarbuandreidaniel/hidroelectrica/tree/52a8ea6b66f00d4ba7e614f1211a21a6e8961a62), versiunea 1.2.3. Copyright (c) 2026 Andrei Sarbu. Licența MIT originală integrală este în `LICENSE.upstream`; licența proiectului este în `LICENSE`.

Nu este afiliată Hidroelectrica S.A. Nu există validare live sau release stabil în acest stadiu.

## Continuitate proiect

Punct de intrare: [PROJECT_MASTER.md](PROJECT_MASTER.md). Pentru migrare în alt chat: [CONVERSATION-HANDOFF.md](docs/CONVERSATION-HANDOFF.md), [AGENTS.md](AGENTS.md), [ROADMAP.md](ROADMAP.md), [CHANGELOG.md](CHANGELOG.md).

[Test diagnostic 0.1.5](docs/DIAGNOSTIC-INSTALL.md). Rezultatele live și HA runtime nu sunt încă validate.

[Instalare directă GitHub, fără ZIP](docs/DIAGNOSTIC-INSTALL.md#instalare-directă-din-github-fără-zip).

### Actualizare 0.1.5
În Marketplace deschide iHidro HA (Diagnostic), actualizează sau redescarcă versiunea din main și repornește HA. Formularul cere numai numele de utilizator și parola, plus confirmarea testului. Toate textele integrării sunt în română. Nu este un release stabil; compatibilitatea loginului live rămâne de validat.

Versiunea 0.1.5 interpretează formele Table observate în APK și raportează tipurile câmpurilor cunoscute dacă răspunsul este incomplet. Actualizează din Marketplace și repornește HA înaintea testului.

0.1.5: corectate metadatele cererii de autentificare conform APK; utilizator și parolă, fără UAN, diagnostic în română. Login live încă nevalidat.

0.1.5: diagnostic extins al răspunsului HTTP 200, fără date de cont. Autentificarea reală rămâne nevalidată.
