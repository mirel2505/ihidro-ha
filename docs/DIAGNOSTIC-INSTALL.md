# iHidro HA 0.1.5 — test experimental, nu versiune stabilă

## Instalare directă în Home Assistant

[![Instalează iHidro HA din Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=mirel2505&repository=ihidro-ha&category=integration)

Home Assistant 2026.11 sau mai nou: apasă butonul, confirmă adăugarea repository-ului personalizat și selectează **Install**. Dacă Marketplace cere conectarea la GitHub, urmează autentificarea din Home Assistant. Nu este necesar HACS separat, Terminal sau descărcarea manuală a unui ZIP.

După instalare, deschide configurarea diagnosticului:

[![Configurează iHidro HA](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=ihidro_ha)

**Atenție:** 0.1.5 este exclusiv diagnostic experimental, fără senzori sau transmitere index. Instalarea și autentificarea live nu au fost validate. Repository-ul nu este încă inclus în catalogul general Marketplace.

Acesta este un test de autentificare manual, fără senzori sau config entry persistent. Nu înlocui o integrare activă fără backup. Instalează numai fișierele __init__.py, config_flow.py, mobile_auth.py, auth_response.py, manifest.json, strings.json, translations/en.json și translations/ro.json în /config/custom_components/ihidro_ha/; pachetul ZIP are directorul custom_components la rădăcină. Păstrează licențele. Transferă și extrage cu metoda de administrare HA pe care o ai disponibilă (de exemplu Samba ori Terminal & SSH), apoi repornește HA. Setări → Dispozitive și servicii → Adaugă integrare → iHidro HA (Diagnostic). Introdu numele de utilizator și parola iHidro, confirmă o încercare, apoi trimite formularul. Nu este necesar UAN. Nu comunica datele contului în chat.

Rezultatele sunt în română și disting etapa de inițializare și autentificare, răspunsul HTTP, formatul și lipsa contractelor sau sesiunii. Contractele detectate nu înseamnă citire live validată. Mesajul de final folosește intenționat async_abort; nu se adaugă integrarea. Dacă HA afișează eroare de încărcare, trimite doar mesajul sanitizat. Nu dezactiva 2FA, nu repeta rapid încercările. Pentru dezinstalare, șterge directorul diagnostic și repornește HA. Nu există validare HA runtime sau server la acest checkpoint.

Referință API HA: https://contributors.home-assistant.io/core/integrations/config-flow/ .

## Instalare directă din GitHub, fără ZIP

Din Terminal & SSH în HA:

```sh
( set -e; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT; git -c credential.helper= clone --depth 1 https://github.com/mirel2505/ihidro-ha.git "$tmp/ihidro-ha"; sh "$tmp/ihidro-ha/scripts/install_ha.sh" /config )
```

Repository-ul este acum public; git clone nu necesită token. Installerul copiază doar fișierele necesare diagnosticului și licențele, refuză suprascrierea unei instalări existente și nu repornește HA automat. Repornește manual și adaugă iHidro HA (Diagnostic). Nu folosește HACS, ZIP sau server intermediar. Această metodă nu este publicare în catalogul oficial HA. Instalarea și loginul live rămân de validat.

### Actualizare 0.1.5
În Marketplace deschide iHidro HA (Diagnostic), actualizează sau redescarcă versiunea din main și repornește HA. Formularul cere numai numele de utilizator și parola, plus confirmarea testului. Toate textele integrării sunt în română. Nu este un release stabil; compatibilitatea loginului live rămâne de validat.

Versiunea 0.1.5 interpretează formele Table observate în APK și raportează tipurile câmpurilor cunoscute dacă răspunsul este incomplet. Actualizează din Marketplace și repornește HA înaintea testului.

0.1.5: corectate metadatele cererii de autentificare conform APK; utilizator și parolă, fără UAN, diagnostic în română. Login live încă nevalidat.

0.1.5: diagnostic extins al răspunsului HTTP 200, fără date de cont. Autentificarea reală rămâne nevalidată.
