---
charset: utf-8
layout: default
title: ReefTech Project Ecosystem
theme: jekyll-theme-cayman
lang: it
---

{% include language-selector.html %}

# I miei strumenti ReefTank

Benvenuto nella documentazione dei miei progetti per acquari di barriera.

<video src="assets/videos/logo_v1.mp4" 
       autoplay 
       loop 
       muted 
       playsinline 
       style="width:100%; border-radius: 8px;height: 390px;object-fit: cover;">
</video>

<!-- generated:flower:start -->

{% include ecosystem-flower.html %}

<nav class="eco-flower" aria-label="Progetti ReefTech" data-open="Apri il progetto" data-hint="Undici progetti che si incastrano tra loro. Ognuno funziona anche da solo.">
  <div class="eco-center">
    <strong>ReefTech</strong>
    <span>Undici progetti che si incastrano tra loro. Ognuno funziona anche da solo.</span>
  </div>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-card" data-repo="ha-reef-card" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component ha-reeftank-component reefbeatEnergyBackup" style="--a:0deg;--x:50.00%;--y:14.00%;--c:#0f7f47">
    <img src="{{ '/assets/flower/ha-reef-card.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Reef Card</span>
    <span class="eco-text"><strong>ha-reef-card</strong><span>La card Lovelace di tutto l&#x27;ecosistema di barriera, e l&#x27;unico modo per modificare i programmi avanzati.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reefbeat-component" data-repo="ha-reefbeat-component" data-links="ha-reef-blueprints reefbeatEnergyBackup ha-reef-card reef-colorimeter" style="--a:32.7273deg;--x:69.46%;--y:19.71%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reefbeat-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefBeat</span>
    <span class="eco-text"><strong>ha-reefbeat-component</strong><span>I dispositivi Red Sea ReefBeat in Home Assistant, in locale e senza cloud.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-aquamedic-component" data-repo="ha-aquamedic-component" data-links="ha-reef-blueprints ha-reef-card reef-colorimeter" style="--a:65.4545deg;--x:82.75%;--y:35.05%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-aquamedic-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Aqua Medic</span>
    <span class="eco-text"><strong>ha-aquamedic-component</strong><span>Pompe di movimento, di risalita, dosatrici e schiumatoi Aqua Medic, tramite l&#x27;API Gizwits.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-vson-component" data-repo="ha-vson-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:98.1818deg;--x:85.63%;--y:55.12%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-vson-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">VSON</span>
    <span class="eco-text"><strong>ha-vson-component</strong><span>Mangiatoie automatiche VSON, tramite il cloud del produttore o in locale dopo il reflash con ESPHome.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-maintenance-component" data-repo="ha-reef-maintenance-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:130.909deg;--x:77.21%;--y:73.57%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reef-maintenance-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Maintenance</span>
    <span class="eco-text"><strong>ha-reef-maintenance-component</strong><span>Pulizia e usura delle apparecchiature con cui Home Assistant non sa parlare.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-colorimeter" data-repo="reef-colorimeter" data-links="ha-reeftank-component ha-reefbeat-component ha-aquamedic-component" style="--a:163.636deg;--x:60.14%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-colorimeter.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Colorimeter</span>
    <span class="eco-text"><strong>reef-colorimeter</strong><span>Legge i test colorimetrici dell&#x27;acqua al posto dell&#x27;occhio, in una camera stampata in 3D, e riporta la nuova dose proposta dalle pompe dosatrici. In fase di sviluppo.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-co2-scrubber" data-repo="reef-co2-scrubber" data-links="" style="--a:196.364deg;--x:39.86%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-co2-scrubber.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">CO₂ Scrubber</span>
    <span class="eco-text"><strong>reef-co2-scrubber</strong><span>Alza il pH togliendo la CO₂ dall&#x27;aria dello schiumatoio, con monitoraggio in Home Assistant. In fase di sviluppo.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-blueprints" data-repo="ha-reef-blueprints" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component" style="--a:229.091deg;--x:22.79%;--y:73.57%;--c:#a86a00">
    <img src="{{ '/assets/flower/ha-reef-blueprints.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Blueprints</span>
    <span class="eco-text"><strong>ha-reef-blueprints</strong><span>Automazioni condivise: manutenzione in ritardo, dispositivo irraggiungibile, test del riscaldatore.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reefbeatEnergyBackup" data-repo="reefbeatEnergyBackup" data-links="ha-reef-card ha-reefbeat-component" style="--a:261.818deg;--x:14.37%;--y:55.12%;--c:#a86a00">
    <img src="{{ '/assets/flower/reefbeatEnergyBackup.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Energy Backup</span>
    <span class="eco-text"><strong>reefbeatEnergyBackup</strong><span>Servizio su Raspberry Pi che tiene in funzione l&#x27;attrezzatura vitale della vasca durante un&#x27;interruzione di corrente.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reeftank-catalog" data-repo="reeftank-catalog" data-links="ha-reeftank-component" style="--a:294.545deg;--x:17.25%;--y:35.05%;--c:#c8431f">
    <img src="{{ '/assets/flower/reeftank-catalog.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Catalog</span>
    <span class="eco-text"><strong>reeftank-catalog</strong><span>Le schede di pesci, invertebrati e piante usate dalla vista dell&#x27;acquario.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reeftank-component" data-repo="ha-reeftank-component" data-links="reeftank-catalog ha-reef-card reef-colorimeter" style="--a:327.273deg;--x:30.54%;--y:19.71%;--c:#c8431f">
    <img src="{{ '/assets/flower/ha-reeftank-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefTank</span>
    <span class="eco-text"><strong>ha-reeftank-component</strong><span>La vasca stessa: scene, organismi e monitoraggio dei parametri dell&#x27;acqua.</span></span>
  </a>
</nav>

<!-- generated:flower:end -->

{% include toc-generator.html %}

* Table of Contents / Sommaire
{:toc}


---

## <img width="38" height="37" alt="image" src="https://images.icon-icons.com/2107/PNG/512/file_type_homeassistant_icon_130543.png" /> Integrazioni e schede Home Assistant

---

> Da Home Assistant 2026.11, HACS fa parte di Home Assistant con il nome di **Marketplace** (*Impostazioni > Marketplace*). Su un Home Assistant più vecchio, gli stessi passaggi funzionano in HACS.

### Integrazioni

#### 🐠 [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component)

**Integrazione locale per l'ecosistema Red Sea ReefBeat.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Gestisci i tuoi dispositivi Red Sea ReefBeat **localmente** (senza cloud): ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.

> ⚠️ Questo non è un repository ufficiale Red Sea. Uso a proprio rischio.

**Funzionalità principali:**
- **Controllo 100% locale** — nessuna dipendenza dal cloud per la maggior parte dei dispositivi
- Rilevamento automatico dei dispositivi sulla rete locale (con modalità manuale e supporto sottoreti)
- Icone personalizzate per tutti i dispositivi ReefBeat
- Notifiche di aggiornamento firmware (con Cloud API opzionale)
- Modalità di aggiornamento configurazione in tempo reale
- **Regolazione del dosaggio** per la ReefDose: dosaggio assistito dai risultati dei test, salamoia regolata sulla salinità
- **Modalità Poseidon** (sperimentale): un relè locale che sostituisce gran parte delle interrogazioni con ciò che i dispositivi inviano, con la cronologia delle dosi e gli allarmi dei dispositivi come eventi Home Assistant
- Supporto multilingue

<!-- generated:beat-devices:start -->

**Dispositivi supportati:**

> ✅ Supportato &nbsp;|&nbsp; 🚧 In corso &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato

| Dispositivo | Modelli | Stato |
|------|------|------|
| **ReefATO+** | RSATO+ | ✅ |
| **ReefControl** | RSCONTROLPRO | ✅ |
| **ReefControl** | RSCONTROLLITE | 🧪 |
| **ReefControl-Power** | RSPOWER6 | ✅ |
| **ReefControl-Power** | RSPOWER8 | 🧪 |
| **ReefDose** | RSDOSE2, RSDOSE4 | ✅ |
| **ReefLed** | G1 (RSLED50/90/160), G2 (RSLED60/115) | ✅ |
| **ReefLed** | G2 (RSLED170) | 🧪 |
| **ReefMat** | RSMAT250, RSMAT500, RSMAT1200 | ✅ |
| **ReefRun** | RSRUN | ✅ |
| **ReefWave** | RSWAVE25, RSWAVE45 | ✅ |

<!-- generated:beat-devices:end -->

**Specificità ReefWave:** ReefWave è l'unico dispositivo legato al cloud ReefBeat. Tre modalità operative sono disponibili — Cloud, Locale e Ibrida — per scegliere l'equilibrio tra controllo locale completo e sincronizzazione con l'app mobile ReefBeat.

**Installazione:** Disponibile direttamente nel [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reefbeat-component&category=integration) — cerca "redsea" o "reefbeat".

---

#### 🌊 [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component)

**Controllo delle pompe Aqua Medic tramite Home Assistant via API cloud Gizwits.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Controlla le tue pompe Aqua Medic da Home Assistant tramite l'API cloud Gizwits (stesso backend dell'app ufficiale Aqua Medic).

<!-- generated:aqua-devices:start -->

**Dispositivi supportati:**

> ✅ Supportato &nbsp;|&nbsp; 🚧 In corso &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato

| Dispositivo | Stato |
|------|------|
| **EcoDrift / SmartDrift x.1 / x.3** (di movimento) | ✅ |
| **DC Runner x.1 / x.2 / x.3** (pompa di risalita) | ✅ |
| **DC Runner** (pompa dello schiumatoio) | ✅ |
| **Reefdoser EVO 3 / EVO 5** (pompa dosometrica) | ✅ |
| **Reefdoser EVO 1** (pompa dosometrica) | 🧪 |

<!-- generated:aqua-devices:end -->

**Funzionalità EcoDrift / SmartDrift:**
- Accensione/spegnimento, tipo d'onda (Impulso/Marea), modalità alimentazione, timer, modalità controllo 0-10V
- Modalità onda: Classica, Sinusoidale, Casuale, Flusso costante
- Collegamento: Indipendente, Master, Slave
- Controllo portata, frequenza e durata alimentazione
- Programma a fasce orarie, fino a 48 fasce
- Sensori diagnostici completi (sovracorrente, sovratensione, surriscaldamento, rotore bloccato, marcia a secco, UART)

**Funzionalità DC Runner:**
- Accensione/spegnimento, modalità alimentazione (pausa 1–60 min), modalità controllo 0-10V
- Controllo portata (30–100%)
- Programma a fasce orarie, fino a 48 fasce
- Sensori di guasto diagnostici (marcia a secco, rotore bloccato, tensione, sovracorrente, sovratemperatura, UART)

**Funzionalità Reefdoser EVO 1 / EVO 3 / EVO 5:**
- Accensione/spegnimento, dosaggio manuale per canale
- Programma di dosaggio per canale (fino a 24 dosi al giorno), modalità intervallo, attivazione del programma
- Calibrazione guidata, un canale alla volta
- Integratore per canale dal catalogo condiviso, dimensione del flacone e volume rimanente, giorni rimanenti con avviso di scorta bassa
- Dosi e volume erogati oggi
- Controllo sulla rete locale (EVO 3 / EVO 5)

[![Guarda il video](https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg)](https://www.youtube.com/watch?v=NVk8CmkF0Xc)

**Installazione:** Cerca «Aqua Medic» in *Impostazioni > Marketplace*.

---

<!-- generated:vson:start -->

#### 🐟 [ha-vson-component](https://github.com/Elwinmage/ha-vson-component)

Alimentatori automatici VSON in Home Assistant tramite l'API cloud VSON. L'alimentatore WP8621 può anche funzionare **totalmente in locale** riflashandolo con [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — stessa scheda, senza cloud.

**Dispositivi supportati:**

> ✅ Supportato &nbsp;|&nbsp; 🚧 In corso &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato

| Dispositivo | Modelli | Stato |
|------|------|------|
| **WP8621 automatic fish feeder** | variants N/E/H/F/B/P/A/C | ✅ |
| **Any other VSON device** | detected | 🧪 |

<!-- generated:vson:end -->

---

<!-- generated:maintenance:start -->

#### 🐙 [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component)

**Tracciamento della manutenzione per le apparecchiature che Home Assistant non raggiunge.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Pompe di movimento, pompe di risalita, schiumatoi, reattori — tutto ciò che pulite a mano. Una voce per marca, un dispositivo per apparecchiatura, quattro entità per attività: un pulsante che registra il lavoro, un numero per l'intervallo, un interruttore per silenziare gli avvisi e una data per retrodatare l'ultimo intervento.

**Funzioni principali:**

- Preset per Tunze, Jebao e apparecchiature generiche, con gli intervalli del produttore quando pubblicati
- Una libreria comune di 22 attività, tradotta in 8 lingue
- Retrodatazione, così una nuova apparecchiatura non parte da «mai fatto»
- Servizio `reef_maintenance.reset` — attaccate un tag NFC sulla pompa e scansionatelo a lavoro finito
- Stesso contratto `reef_role` delle integrazioni connesse: le attività compaiono nella vista manutenzione della scheda

**Installazione:** Cercate "reef-maintenance" in *Impostazioni > Marketplace*.

<!-- generated:maintenance:end -->

---

<!-- generated:reeftank:start -->

#### 🐟 [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component)

**Un'immagine viva del vostro acquario sulla plancia.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/doc/img/preview.webp" width="70%" alt="ReefTank"/></p>

L'integrazione dietro la scheda acquario di ha-reef-card: la vostra foto, l'acqua illuminata dalle vostre vere lampade, pesci e coralli animati, e sopra i vostri dispositivi ed entità. Conserva gli acquari, le loro immagini e la loro fauna, e registra le alimentazioni.

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-freshwater-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-freshwater.mp4" type="video/mp4">
</video>
<figcaption><em>Da una foto a una vasca d'acqua dolce</em></figcaption>
</figure>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-reef-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-reef.mp4" type="video/mp4">
</video>
<figcaption><em>Da una foto a una vasca di barriera da 2000 L</em></figcaption>
</figure>

**Funzioni principali:**

- Contornate l'acqua, la sabbia e le rocce sulla vostra foto — o disegnate la vasca con texture di roccia e sabbia
- Pesci in banco, in acque libere, sulla sabbia o che spuntano dalla tana, e di notte si nascondono dietro le rocce
- Acqua tinta dalle vostre lampade (ReefLED o qualsiasi luce), coralli che ondeggiano con le pompe
- Alimentazioni registrate da alimentatori, scorciatoie o un servizio; numero di pesci e coralli come sensori; pH e ORP sorvegliati rispetto alla cronologia della vasca
- Specie dal [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), aggiornate automaticamente
- Vasca marina, d'acqua dolce o salmastra: l'editor propone solo le specie che vivono nella vostra acqua
- Test dell'acqua (KH, Ca, Mg, NO3, PO4…) registrati dalla scheda o con un servizio e conservati come sensori, uno per parametro
- Il vostro acquario mostrato dal vivo al suo posto nella vista 3D della vostra casa, con [House View](https://github.com/Elwinmage/ha-house-view-component) ([video](https://youtu.be/MyXz5AVbtJI))

**Installazione:** Cercate "ReefTank" in *Impostazioni > Marketplace*, e installate ha-reef-card per la scheda.

<!-- generated:reeftank:end -->

---

### Schede

#### 🪸 [ha-reef-card](https://github.com/Elwinmage/ha-reef-card)

**Scheda Lovelace personalizzata per dashboard di barriera.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Lit](https://img.shields.io/badge/Lit-3.3-blue?style=flat-square&logo=lit)](https://lit.dev/)

La **Reef Card** per Home Assistant ti aiuta a gestire il tuo acquario di barriera direttamente dalla dashboard. Combinata con [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), rileva e supporta automaticamente i tuoi dispositivi Red Sea (ReefBeat).

> I dispositivi non-Redsea possono essere supportati — [richiedilo qui](https://github.com/Elwinmage/ha-reef-card/discussions/2).

<!-- generated:card-devices:start -->

**Dispositivi supportati:**

> ✅ Supportato &nbsp;|&nbsp; 🚧 In corso &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato

| Dispositivo | Stato | Punti di forza |
|------|------|------|
| **ReefDose (RSDOSE2/4)** | ✅ | Pianificazione completa, dosaggio manuale, adescamento e calibrazione, gestione dei supplementi, monitoraggio dei consumi, regolazione del dosaggio (assistito, salamoia), cronologia delle dosi |
| **ReefMat (RSMAT250/500/1200)** | ✅ | Stato del rotolo animato, avanzamento manuale/automatico/programmato, stato del sensore, grafici settimanali e mensili |
| **ReefRun (RSRUN)** | ✅ | Controllo della velocità della pompa, editor dei programmi, gestione della sovraschiumazione |
| **ReefATO+** | ✅ | Livello dell'acqua, sonda perdite, diagnostica pompa, grafico dei consumi, buzzer perdite |
| **ReefControl (RSCONTROLPRO)** | ✅ | Sonde con barre di livello, tendenze e storico 7 giorni, calibrazione guidata pH/EC/ORP/temperatura, porte 12V, ATO, buzzer, multipresa associata |
| **ReefControl (RSCONTROLLITE)** | 🧪 | Sonde con barre di livello, tendenze e storico 7 giorni, calibrazione guidata pH/EC/ORP/temperatura, porte 12V, ATO, buzzer, multipresa associata |
| **ReefControl-Power (RSPOWER6)** | ✅ | Controllo per presa, modalità acceso/spento/programma/sonda, dispositivi collegati, sonda di temperatura locale o collegamento ReefControl |
| **ReefControl-Power (RSPOWER8)** | 🧪 | Controllo per presa, modalità acceso/spento/programma/sonda, dispositivi collegati, sonda di temperatura locale o collegamento ReefControl |
| **ReefLed (G1)** | ✅ | Cielo con sole e luna, fascio con il programma del giorno, cursori intensità/colore o bianco/blu, editor dei programmi (kelvin o bianco/blu, nuvole), modalità meteo, gruppi con alba sfalsata, acclimatazione |
| **ReefLed (G2)** | 🧪 | Cielo con sole e luna, fascio con il programma del giorno, cursori intensità/colore o bianco/blu, editor dei programmi (kelvin o bianco/blu, nuvole), modalità meteo, gruppi con alba sfalsata, acclimatazione |
| **ReefWave (RSWAVE25/45)** | ✅ | Vista animata della pompa, velocità e direzione, libreria delle onde, editor del programma a fasce orarie, gruppi di pompe |
| **Aqua Medic EcoDrift / SmartDrift** | ✅ | Velocità della pompa sull'immagine, guasti, pausa alimentazione, editor del programma a fasce orarie |
| **Aqua Medic DC Runner (return, skimmer)** | ✅ | Vista pompa di risalita o dello schiumatoio secondo il ruolo nell'integrazione, velocità, guasti, editor del programma a fasce orarie |
| **Aqua Medic Reefdoser EVO 3 / EVO 5** | ✅ | La stessa vista della ReefDose: flacone di integratore e tubo colorato per canale, livello e giorni rimanenti, avanzamento della dose giornaliera, dosaggio manuale, editor del programma di dosaggio, calibrazione, coda delle prossime dosi |
| **Aqua Medic Reefdoser EVO 1** | 🧪 | La stessa vista della ReefDose: flacone di integratore e tubo colorato per canale, livello e giorni rimanenti, avanzamento della dose giornaliera, dosaggio manuale, editor del programma di dosaggio, calibrazione, coda delle prossime dosi |
| **Chihiros dosing pumps (2 / 4 heads)** | ✅ | La stessa vista della Reefdoser EVO, via Bluetooth tramite un'integrazione chihiros e ha-reeftank-component: integratore, editor del programma, dosaggio assistito, attività di manutenzione |
| **Seneye Reef / Home / Pond** | ✅ | Anelli o indicatori per temperatura, pH, NH3, O2 e luce, tendenze, intervalli dei parametri dell'acqua, alimenta le misure dell'acquario |
| **Energy Backup (reefbeatEnergyBackup)** | ✅ | Flussi di energia di rete, batteria e pompe, disegnati con Power Flow Card Plus |
| **VSON fish feeder (hacked, ESPHome)** | ✅ | Immagine viva della mangiatoia, fasce di alimentazione, avviso riserva, alimenta ora |
| **Aquarium view (ha-reeftank-component)** | ✅ | La foto della tua vasca con dispositivi ed entità in tempo reale, acqua tinta dalle tue lampade, pesci e coralli animati, editor di scena a sette schede |

<!-- generated:card-devices:end -->

**Punti di forza ReefDose:**
- Scheda a 6 zone: config/WiFi, stati, dosaggio manuale con scorciatoie, pianificazione per testina con progresso circolare, gestione integratori con immagini di marca, e coda delle prossime dosi
- Supporto flussi di adescamento e calibrazione
- Finestre di regolazione del dosaggio: dosaggio assistito, salamoia con il suo grafico di salinità
- Libreria integratori con immagini per Red Sea, Tropic Marin, Quantum, ATI, Aqua Forest e altri

**Punti di forza ReefMat:**
- Scheda a 7 zone con sfondo animato che cambia in base all'utilizzo del rullo (0%–100%)
- Info in tempo reale del rullo: lunghezza residua, media giornaliera, giorni rimanenti stimati
- Controlli di avanzamento manuale, automatico e programmato
- Visualizzazione stato sensore di livello (connesso, disconnesso, sporco)
- Grafici di consumo settimanali e mensili

**Vista acquario:** una seconda card, `custom:reef-aquarium-card`, mostra un'immagine viva della tua vasca. Richiede [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component).

**Installazione:** Disponibile direttamente nel [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reef-card&category=plugin) — cerca "reef-card".

**Configurazione:** Senza il parametro `device`, la scheda rileva automaticamente tutti i dispositivi ReefBeat e ti permette di scegliere. Imposta il parametro `device` per forzare un dispositivo specifico.

<!-- generated:card-videos:start -->

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=Qee5LH0T9wQ"><img src="https://img.youtube.com/vi/Qee5LH0T9wQ/0.jpg" alt="Demo ReefDose" width="300"/></a><br/><em>Demo ReefDose</em></td>
<td><a href="https://www.youtube.com/watch?v=yyNyUSitb1E"><img src="https://img.youtube.com/vi/yyNyUSitb1E/0.jpg" alt="Demo ReefMat" width="300"/></a><br/><em>Demo ReefMat</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=Xxv38OPqiGI"><img src="https://img.youtube.com/vi/Xxv38OPqiGI/0.jpg" alt="Demo ReefRun" width="300"/></a><br/><em>Demo ReefRun</em></td>
<td><a href="https://www.youtube.com/watch?v=Ko46fHonOP4"><img src="https://img.youtube.com/vi/Ko46fHonOP4/0.jpg" alt="Demo Manutenzione" width="300"/></a><br/><em>Demo Manutenzione</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=2R0DHp2eqT4"><img src="https://img.youtube.com/vi/2R0DHp2eqT4/0.jpg" alt="Demo ReefATO+" width="300"/></a><br/><em>Demo ReefATO+</em></td>
<td><a href="https://www.youtube.com/watch?v=voFobfc7Slk"><img src="https://img.youtube.com/vi/voFobfc7Slk/0.jpg" alt="Demo ReefControl & ReefControl-Power" width="300"/></a><br/><em>Demo ReefControl & ReefControl-Power</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=pA49z8QjTN4"><img src="https://img.youtube.com/vi/pA49z8QjTN4/0.jpg" alt="Demo ReefLed" width="300"/></a><br/><em>Demo ReefLed</em></td>
<td><a href="https://www.youtube.com/watch?v=sYVeE0zV3eo"><img src="https://img.youtube.com/vi/sYVeE0zV3eo/0.jpg" alt="Demo ReefWave" width="300"/></a><br/><em>Demo ReefWave</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Demo Aqua Medic" width="300"/></a><br/><em>Demo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Demo Reefdoser EVO" width="300"/></a><br/><em>Demo Reefdoser EVO</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=ZtYobmQZf9k"><img src="https://img.youtube.com/vi/ZtYobmQZf9k/0.jpg" alt="Demo vista acquario" width="300"/></a><br/><em>Demo vista acquario</em></td>
<td><a href="https://www.youtube.com/watch?v=MyXz5AVbtJI"><img src="https://img.youtube.com/vi/MyXz5AVbtJI/0.jpg" alt="Demo House View (vista 3D della casa)" width="300"/></a><br/><em>Demo House View (vista 3D della casa)</em></td>
</tr>
</table>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/assisted-dosing-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/assisted-dosing.mp4" type="video/mp4">
</video>
<figcaption><em>Dosaggio assistito: KH, iodio e reef-colorimeter su tre pompe dosatrici</em></figcaption>
</figure>

<!-- generated:card-videos:end -->

---

## 🔌 Infrastruttura

---

#### ⚡ [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup)

**Sistema autonomo di backup a batteria per acquari di barriera Red Sea.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Mantieni ReefWave, ReefRun e DC Skimmer in funzione durante le interruzioni di corrente con una batteria LiFePO₄ 24V, un Raspberry Pi e una riduzione intelligente delle pompe.

<img src="https://github.com/Elwinmage/reefbeatEnergyBackup/raw/main/docs/images/power-flow-card.png" />

**Funzionalità principali:**
- **Monitoraggio batteria** via INA226 (I2C) + caricabatterie Victron BLE opzionale
- **Rilevamento istantaneo** delle interruzioni tramite relè 230V su GPIO
- **Riduzione progressiva** delle pompe — livelli SoC calcolati da un'autonomia target
- **Failover rete a 3 livelli** — Ethernet → Wi-Fi → hotspot mirror autonomo
- **Failover 4G/LTE** — notifiche e accesso cloud ReefBeat via modem USB o tethering
- **Notifiche push** via [ntfy.sh](https://ntfy.sh) (gratuito, senza account)
- **Integrazione Home Assistant** — auto-discovery MQTT, entità aggiornamento, blueprint test batteria
- **Watchdog della modalità Poseidon** — sorveglia il relè MQTT di ha-reefbeat-component e riporta i dispositivi in modalità normale quando cade
- **Auto-aggiornamento** — controlla GitHub, pulsante "Installa" in HA

**Livelli hardware:**

| Livello | Cosa ottieni | Budget |
|---------|-------------|--------|
| **1 — Base** | Batteria + cavi, backup passivo | ~290 € |
| **2 — Normale** *(consigliato)* | + RPi + INA226 + relè, monitoraggio & automazione | ~402 € |
| **3 — Avanzato** | + Caricabatterie Victron BLE, interruttore smart, modem 4G | ~664 € |

**Installazione:**
```bash
curl -sL https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/install.sh | sudo bash
```

> Funziona autonomamente o come complemento a [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) per una gestione completa dell'acquario.

---

<!-- generated:blueprints:start -->

#### 🐬 [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints)

**Blueprint di automazione per tutto l'ecosistema.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-blueprints/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Vi avvisa sul telefono delle manutenzioni scadute, trovate tramite l'attributo comune `reef_role` per coprire tutte le integrazioni, e dei dispositivi diventati irraggiungibili. Prova i riscaldatori uno alla volta e vi avvisa quando un relè è spento ma il suo apparecchio consuma ancora. Otto lingue, un pulsante di importazione per lingua.

**Installazione:** importate dal repository, un pulsante per lingua.

<!-- generated:blueprints:end -->

---

<!-- generated:colorimeter:start -->

#### 🧪 [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter)

**Legge i vostri test dell'acqua al posto dell'occhio.**

🚧 **In fase di sviluppo**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Una camera stampata in 3D e una scheda ESP32-S3 con fotocamera: la provetta viene letta sotto una luce sempre uguale di fronte alla scala dei colori del suo kit, fotografata una volta. Timer di reazione, riconoscimento del test dal colore, da solo (schermo e pulsanti), dalla sua pagina o da Home Assistant. Ogni valore viene registrato in ha-reeftank-component e torna con la sua tendenza e la dose che una ReefDose (redsea), una Reefdoser EVO (aquamedic) o una pompa Chihiros (reeftank) in dosaggio assistito ne ricava: sì la imposta sulla pompa, no la lascia in sospeso.

**Installazione:** pezzi stampati, poi un'immagine pronta programmata dal browser (ESPHome); la guida, in otto lingue, è nel repository.

<!-- generated:colorimeter:end -->

---

<!-- generated:scrubber:start -->

#### 🫧 [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber)

**Alza il pH della vasca togliendo la CO₂ dall'aria dello schiumatoio.**

🚧 **In fase di sviluppo**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)](https://github.com/Elwinmage/reef-co2-scrubber/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Uno scrubber di CO₂ a ricircolo (calce sodata) stampato in 3D: l'aria del bicchiere dello schiumatoio ripassa nella calce sodata invece di uscire nella stanza. Con la sua trappola per l'acqua e il monitoraggio in Home Assistant: consumo della calce sodata visto da una fotocamera, flusso d'aria e livello della trappola, la sua scheda Lovelace e un blueprint per i tre avvisi.

**Installazione:** pezzi stampati (STL e STEP), poi il firmware (MQTT o ESPHome); la guida è in inglese e in francese.

<!-- generated:scrubber:end -->

---

## 📐 Modelli 3D

### ReefRun DC Skimmer
#### 📦 [*Strumento per girante skimmer DC Red Sea*](https://www.thingiverse.com/thing:7313258)


<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer id="aquarium-model"
                src="assets/models/redsea-key.glb"
                alt="Chiave Red Sea 3D"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

<script>
  const modelViewer = document.querySelector("#aquarium-model");
  modelViewer.addEventListener("load", () => {
    const width = modelViewer.clientWidth;
    const height = modelViewer.clientHeight;
    if (width === 0 || height === 0) {
        modelViewer.style.width = "100%";
        modelViewer.style.height = "500px";
    }
  });
</script>

**Dimostrazione video:**
<video width="100%" height="auto" controls poster="assets/models/redsea-key.png" style="border-radius: 8px; margin: 20px 0; background: #000;">
  <source src="assets/videos/redsea_skimmer.webm" type="video/webm">
  Your browser does not support the video tag.
</video>


<!-- generated:skimmer-risers:start -->

#### 📦 [*Rialzi per i piedini dello skimmer DC Red Sea*](https://www.thingiverse.com/thing:7420525)

Rialzi per i piedini dello schiumatoio DC Red Sea, per regolarne l'altezza nella sump. Quattro versioni: 80, 70, 60 e 50 mm.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-skimmer-risers.glb"
                alt="Rialzi per i piedini dello skimmer DC Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

### Test dell'acqua

#### 📦 [*Organizer per test di acquario marino Red Sea*](https://www.thingiverse.com/thing:7429899)

Un sistema di contenimento per i kit di test dell'acqua marina Red Sea.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-tests-organizer.glb"
                alt="Organizer per test di acquario marino Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

<!-- generated:skimmer-risers:end -->

---

<!-- generated:contact:start -->

## 💬 Contatti e supporto

- **Domande e richieste di funzionalità:** aprite una discussione sul progetto interessato — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues) · [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber/issues)
- **Segnalazione bug:** aprite una issue sullo stesso progetto, con i dettagli.
- **Sostieni il progetto:** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
