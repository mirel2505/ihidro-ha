# iHidro HA 0.1.1 — test experimental, nu versiune stabilă

Acesta este un test de autentificare manual, fără senzori sau config entry persistent. Nu înlocui o integrare activă fără backup. Instalează numai fișierele __init__.py, config_flow.py, mobile_auth.py, manifest.json, strings.json, translations/en.json și translations/ro.json în /config/custom_components/ihidro_ha/; pachetul ZIP are directorul custom_components la rădăcină. Păstrează licențele. Transferă și extrage cu metoda de administrare HA pe care o ai disponibilă (de exemplu Samba ori Terminal & SSH), apoi repornește HA. Setări → Dispozitive și servicii → Adaugă integrare → iHidro HA (Diagnostic). Introdu e-mailul, parola și codul de cont contract UAN (nu POD), confirmă o încercare, apoi trimite formularul. Nu comunica datele contului în chat.

Rezultate: LOGIN_OK (contract/token primit; fără test citire), BOOTSTRAP_FAILED (inițializare nereușită), LOGIN_UNVERIFIED (login neconfirmat, inclusiv posibile 2FA sau refuz), LOGIN_TIMEOUT, LOGIN_ERROR. Mesajul de final folosește intenționat async_abort; nu se adaugă integrarea. Dacă HA afișează eroare de încărcare, trimite doar mesajul sanitizat. Nu dezactiva 2FA, nu repeta rapid încercările. Pentru dezinstalare, șterge directorul diagnostic și repornește HA. Nu există validare HA runtime sau server la acest checkpoint.

Referință API HA: https://contributors.home-assistant.io/core/integrations/config-flow/ .

## Instalare directă din GitHub, fără ZIP

Din Terminal & SSH în HA:

```sh
( set -e; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT; git -c credential.helper= clone --depth 1 https://github.com/mirel2505/ihidro-ha.git "$tmp/ihidro-ha"; sh "$tmp/ihidro-ha/scripts/install_ha.sh" /config )
```

Repository-ul rămâne privat. Dacă Git solicită autentificare, folosește username GitHub și un token fine-grained temporar, limitat la acest repository, Contents read-only. Introdu-l doar în promptul Git, niciodată în comandă, chat sau fișiere. Installerul copiază doar fișierele necesare diagnosticului și licențele, refuză suprascrierea unei instalări existente și nu repornește HA automat. Repornește manual și adaugă iHidro HA (Diagnostic). Nu folosește HACS, ZIP sau server intermediar. Această metodă nu este publicare în catalogul oficial HA. Instalarea și loginul live rămân de validat.
