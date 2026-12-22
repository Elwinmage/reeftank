---
charset: utf-8
layout: default
title: ReefTech Project Ecosystem
theme: jekyll-theme-cayman
lang: fr
---

{% include language-selector.html %}

# Mes outils ReefTank

Bienvenue sur la documentation de mes projets pour aquarium récifal.

<video src="assets/videos/logo_v1.mp4" 
       autoplay 
       loop 
       muted 
       playsinline 
       style="width:100%; border-radius: 8px;height: 390px;object-fit: cover;">
</video>

<!-- generated:flower:start -->

{% include ecosystem-flower.html %}

<nav class="eco-flower" aria-label="Projets ReefTech" data-open="Ouvrir le projet" data-hint="Onze projets qui s&#x27;emboîtent. Chacun fonctionne aussi seul.">
  <div class="eco-center">
    <strong>ReefTech</strong>
    <span>Onze projets qui s&#x27;emboîtent. Chacun fonctionne aussi seul.</span>
  </div>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-card" data-repo="ha-reef-card" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component ha-reeftank-component reefbeatEnergyBackup" style="--a:0deg;--x:50.00%;--y:14.00%;--c:#0f7f47">
    <img src="{{ '/assets/flower/ha-reef-card.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Reef Card</span>
    <span class="eco-text"><strong>ha-reef-card</strong><span>La carte Lovelace de tout l&#x27;écosystème récifal, et le seul moyen d&#x27;éditer les programmes avancés.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reefbeat-component" data-repo="ha-reefbeat-component" data-links="ha-reef-blueprints reefbeatEnergyBackup ha-reef-card reef-colorimeter" style="--a:32.7273deg;--x:69.46%;--y:19.71%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reefbeat-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefBeat</span>
    <span class="eco-text"><strong>ha-reefbeat-component</strong><span>Les appareils Red Sea ReefBeat dans Home Assistant, en local et sans cloud.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-aquamedic-component" data-repo="ha-aquamedic-component" data-links="ha-reef-blueprints ha-reef-card reef-colorimeter" style="--a:65.4545deg;--x:82.75%;--y:35.05%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-aquamedic-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Aqua Medic</span>
    <span class="eco-text"><strong>ha-aquamedic-component</strong><span>Pompes de brassage, de remontée, doseuses et écumeurs Aqua Medic, via l&#x27;API Gizwits.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-vson-component" data-repo="ha-vson-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:98.1818deg;--x:85.63%;--y:55.12%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-vson-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">VSON</span>
    <span class="eco-text"><strong>ha-vson-component</strong><span>Distributeurs de nourriture VSON, par le cloud du fabricant ou en local après reflashage en ESPHome.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-maintenance-component" data-repo="ha-reef-maintenance-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:130.909deg;--x:77.21%;--y:73.57%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reef-maintenance-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Maintenance</span>
    <span class="eco-text"><strong>ha-reef-maintenance-component</strong><span>Nettoyage et usure des équipements auxquels Home Assistant ne sait pas parler.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-colorimeter" data-repo="reef-colorimeter" data-links="ha-reeftank-component ha-reefbeat-component ha-aquamedic-component" style="--a:163.636deg;--x:60.14%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-colorimeter.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Colorimeter</span>
    <span class="eco-text"><strong>reef-colorimeter</strong><span>Lit les tests d&#x27;eau colorimétriques à la place de l&#x27;œil, dans une chambre imprimée en 3D, et rapporte la nouvelle dose que proposent les pompes doseuses. En cours de développement.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-co2-scrubber" data-repo="reef-co2-scrubber" data-links="" style="--a:196.364deg;--x:39.86%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-co2-scrubber.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">CO₂ Scrubber</span>
    <span class="eco-text"><strong>reef-co2-scrubber</strong><span>Remonte le pH en retirant le CO₂ de l&#x27;air de l&#x27;écumeur, avec un suivi dans Home Assistant. En cours de développement.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-blueprints" data-repo="ha-reef-blueprints" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component" style="--a:229.091deg;--x:22.79%;--y:73.57%;--c:#a86a00">
    <img src="{{ '/assets/flower/ha-reef-blueprints.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Blueprints</span>
    <span class="eco-text"><strong>ha-reef-blueprints</strong><span>Automatisations partagées : entretien en retard, appareil injoignable, test de chauffage.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reefbeatEnergyBackup" data-repo="reefbeatEnergyBackup" data-links="ha-reef-card ha-reefbeat-component" style="--a:261.818deg;--x:14.37%;--y:55.12%;--c:#a86a00">
    <img src="{{ '/assets/flower/reefbeatEnergyBackup.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Energy Backup</span>
    <span class="eco-text"><strong>reefbeatEnergyBackup</strong><span>Service sur Raspberry Pi qui tient le matériel vital du bac pendant une coupure de courant.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reeftank-catalog" data-repo="reeftank-catalog" data-links="ha-reeftank-component" style="--a:294.545deg;--x:17.25%;--y:35.05%;--c:#c8431f">
    <img src="{{ '/assets/flower/reeftank-catalog.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Catalog</span>
    <span class="eco-text"><strong>reeftank-catalog</strong><span>Les fiches de poissons, d&#x27;invertébrés et de plantes utilisées par la vue aquarium.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reeftank-component" data-repo="ha-reeftank-component" data-links="reeftank-catalog ha-reef-card reef-colorimeter" style="--a:327.273deg;--x:30.54%;--y:19.71%;--c:#c8431f">
    <img src="{{ '/assets/flower/ha-reeftank-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefTank</span>
    <span class="eco-text"><strong>ha-reeftank-component</strong><span>Le bac lui-même : scènes, vivant et suivi des paramètres de l&#x27;eau.</span></span>
  </a>
</nav>

<!-- generated:flower:end -->

{% include toc-generator.html %}

* Table of Contents / Sommaire
{:toc}


---

## <img width="38" height="37" alt="image" src="https://images.icon-icons.com/2107/PNG/512/file_type_homeassistant_icon_130543.png" /> Intégrations et cartes Home Assistant

---

> Depuis Home Assistant 2026.11, HACS fait partie de Home Assistant sous le nom de **Marketplace** (*Paramètres > Marketplace*). Sur un Home Assistant plus ancien, les mêmes étapes fonctionnent dans HACS.

### Intégrations

#### 🐠 [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component)

**Intégration locale pour l'écosystème Red Sea ReefBeat.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Gérez vos appareils Red Sea ReefBeat **localement** (sans cloud) : ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun et ReefWave.

> ⚠️ Ceci n'est pas un dépôt officiel Red Sea. Utilisation à vos risques et périls.

**Fonctionnalités clés :**
- **Contrôle 100% local** — aucune dépendance au cloud pour la plupart des appareils
- Détection automatique des appareils sur le réseau local (avec mode manuel et support sous-réseau)
- Icônes personnalisées pour tous les appareils ReefBeat
- Notifications de mise à jour du firmware (via Cloud API optionnelle)
- Mode de mise à jour en temps réel de la configuration
- **Régulation du dosage** pour la ReefDose : dosage assisté d'après vos résultats de test, saumure régulée sur la salinité
- **Mode Poseidon** (expérimental) : un relais local qui remplace l'essentiel du relevé par ce que les appareils poussent, avec l'historique des doses et les alarmes des appareils en événements Home Assistant
- Support multilingue

<!-- generated:beat-devices:start -->

**Appareils supportés :**

> ✅ Supporté &nbsp;|&nbsp; 🚧 En cours &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté

| Appareil | Modèles | Statut |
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

**Spécificités ReefWave :** Le ReefWave est le seul appareil lié au cloud ReefBeat. Trois modes de fonctionnement sont disponibles — Cloud, Local et Hybride — pour choisir l'équilibre entre contrôle local total et synchronisation avec l'application mobile ReefBeat.

**Installation :** Disponible directement dans la [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reefbeat-component&category=integration) — recherchez "redsea" ou "reefbeat".

---

#### 🌊 [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component)

**Contrôle des pompes Aqua Medic via Home Assistant grâce à l'API cloud Gizwits.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Contrôlez vos pompes Aqua Medic depuis Home Assistant via l'API cloud Gizwits (même backend que l'application officielle Aqua Medic).

<!-- generated:aqua-devices:start -->

**Appareils supportés :**

> ✅ Supporté &nbsp;|&nbsp; 🚧 En cours &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté

| Appareil | Statut |
|------|------|
| **EcoDrift / SmartDrift x.1 / x.3** (brassage) | ✅ |
| **DC Runner x.1 / x.2 / x.3** (pompe de remontée) | ✅ |
| **DC Runner** (pompe d'écumeur) | ✅ |
| **Reefdoser EVO 3 / EVO 5** (pompe doseuse) | ✅ |
| **Reefdoser EVO 1** (pompe doseuse) | 🧪 |

<!-- generated:aqua-devices:end -->

**Fonctionnalités EcoDrift / SmartDrift :**
- Marche/arrêt, type de vague (Pulse/Marée), mode nourrissage, minuterie, mode contrôle 0-10V
- Modes de vagues : Classique, Sinusoïdale, Aléatoire, Flux constant
- Liaison : Indépendant, Maître, Esclave
- Contrôle du débit, de la fréquence et de la durée de nourrissage
- Programme par créneaux, jusqu'à 48 créneaux
- Capteurs de diagnostic complets (surintensité, surtension, surchauffe, rotor bloqué, marche à sec, UART)

**Fonctionnalités DC Runner :**
- Marche/arrêt, mode nourrissage (pause 1–60 min), mode contrôle 0-10V
- Contrôle du débit (30–100%)
- Programme par créneaux, jusqu'à 48 créneaux
- Capteurs de défaut de diagnostic (marche à sec, rotor bloqué, tension, surintensité, surchauffe, UART)

**Fonctionnalités Reefdoser EVO 1 / EVO 3 / EVO 5 :**
- Marche/arrêt, dosage manuel par canal
- Programme de doses par canal (jusqu'à 24 doses par jour), mode intervalle, activation du programme
- Calibration guidée, un canal à la fois
- Supplément par canal tiré du catalogue partagé, taille du flacon et volume restant, jours restants avec alerte de stock bas
- Doses et volume distribués aujourd'hui
- Pilotage sur le réseau local (EVO 3 / EVO 5)

[![Regarder la vidéo](https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg)](https://www.youtube.com/watch?v=NVk8CmkF0Xc)

**Installation :** Cherchez « Aqua Medic » dans *Paramètres > Marketplace*.

---

<!-- generated:vson:start -->

#### 🐟 [ha-vson-component](https://github.com/Elwinmage/ha-vson-component)

Distributeurs de nourriture VSON dans Home Assistant via l'API cloud VSON. Le distributeur WP8621 peut aussi fonctionner **100 % en local** en le reflashant avec [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — même carte, sans cloud.

**Appareils supportés :**

> ✅ Supporté &nbsp;|&nbsp; 🚧 En cours &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté

| Appareil | Modèles | Statut |
|------|------|------|
| **WP8621 automatic fish feeder** | variants N/E/H/F/B/P/A/C | ✅ |
| **Any other VSON device** | detected | 🧪 |

<!-- generated:vson:end -->

---

<!-- generated:maintenance:start -->

#### 🐙 [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component)

**Suivi de maintenance pour le matériel que Home Assistant ne voit pas.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Pompes de brassage, pompes de remontée, écumeurs, réacteurs — tout ce que vous entretenez à la main. Une entrée par marque, un appareil par équipement, quatre entités par tâche : un bouton qui enregistre l'intervention, un nombre pour l'intervalle, un interrupteur pour couper les alertes et une date pour antidater la dernière intervention.

**Fonctions principales :**

- Préréglages Tunze, Jebao et matériel générique, avec les intervalles du fabricant quand il en publie
- Une bibliothèque commune de 22 tâches, traduite en 8 langues
- Antidatage, pour qu'un nouvel équipement ne démarre pas à « jamais fait »
- Service `reef_maintenance.reset` — collez un tag NFC sur la pompe et scannez-le une fois le travail terminé
- Même contrat `reef_role` que les intégrations connectées : les tâches arrivent dans la vue maintenance de la carte

**Installation :** Cherchez "reef-maintenance" dans *Paramètres > Marketplace*.

<!-- generated:maintenance:end -->

---

<!-- generated:reeftank:start -->

#### 🐟 [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component)

**Une image vivante de votre aquarium sur le tableau de bord.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/doc/img/preview.webp" width="70%" alt="ReefTank"/></p>

L'intégration derrière la carte aquarium de ha-reef-card : votre photo, l'eau éclairée par vos vraies lampes, des poissons et des coraux animés, et vos appareils et entités dessus. Elle stocke les aquariums, leurs images et leur population, et enregistre les nourrissages.

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-freshwater-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-freshwater.mp4" type="video/mp4">
</video>
<figcaption><em>D'une photo à un bac d'eau douce</em></figcaption>
</figure>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-reef-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-reef.mp4" type="video/mp4">
</video>
<figcaption><em>D'une photo à un récifal de 2000 L</em></figcaption>
</figure>

**Fonctions principales :**

- Détourez l'eau, le sable et les roches sur votre propre photo — ou dessinez le bac avec des textures de roche et de sable
- Des poissons en banc, en pleine eau, sur le sable ou qui sortent la tête de leur terrier, et se cachent derrière les roches la nuit
- L'eau teintée par vos lampes (ReefLED ou n'importe quelle lumière), des coraux qui ondulent avec les pompes
- Nourrissages enregistrés depuis les nourrisseurs, les raccourcis ou un service ; nombre de poissons et de coraux en capteurs; pH et ORP surveillés par rapport à l'historique du bac
- Espèces du [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), tenues à jour automatiquement
- Bac marin, d'eau douce ou saumâtre : l'éditeur ne propose que les espèces qui vivent dans votre eau
- Tests d'eau (KH, Ca, Mg, NO3, PO4…) saisis depuis la carte ou par un service et gardés en capteurs, un par paramètre
- Votre aquarium affiché en direct sur son bac dans la vue 3D de votre maison, avec [House View](https://github.com/Elwinmage/ha-house-view-component) ([vidéo](https://youtu.be/MyXz5AVbtJI))

**Installation :** Cherchez "ReefTank" dans *Paramètres > Marketplace*, et installez ha-reef-card pour la carte.

<!-- generated:reeftank:end -->

---

### Cartes

#### 🪸 [ha-reef-card](https://github.com/Elwinmage/ha-reef-card)

**Carte Lovelace personnalisée pour les tableaux de bord récifaux.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Lit](https://img.shields.io/badge/Lit-3.3-blue?style=flat-square&logo=lit)](https://lit.dev/)

La **Reef Card** pour Home Assistant vous aide à gérer votre aquarium récifal directement depuis votre tableau de bord. Combinée avec [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), elle détecte et supporte automatiquement vos appareils Red Sea (ReefBeat).

> Les appareils non-Redsea peuvent aussi être supportés — [demandez ici](https://github.com/Elwinmage/ha-reef-card/discussions/2).

<!-- generated:card-devices:start -->

**Appareils supportés :**

> ✅ Supporté &nbsp;|&nbsp; 🚧 En cours &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté

| Appareil | Statut | Points forts |
|------|------|------|
| **ReefDose (RSDOSE2/4)** | ✅ | Planification complète, dosage manuel, amorçage et calibration, gestion des suppléments, suivi de l'utilisation, régulation du dosage (assisté, saumure), historique des doses |
| **ReefMat (RSMAT250/500/1200)** | ✅ | État du rouleau animé, avance manuelle/auto/programmée, état du capteur, graphiques hebdo et mensuels |
| **ReefRun (RSRUN)** | ✅ | Contrôle de la vitesse de pompe, éditeur de programmes, gestion du surécumage |
| **ReefATO+** | ✅ | Niveau d'eau, sonde de fuite, diagnostic pompe, graphe de consommation, buzzer de fuite |
| **ReefControl (RSCONTROLPRO)** | ✅ | Sondes avec barres de niveau, tendances et historique 7 jours, calibration guidée pH/EC/ORP/température, ports 12V, ATO, buzzer, multiprise appairée |
| **ReefControl (RSCONTROLLITE)** | 🧪 | Sondes avec barres de niveau, tendances et historique 7 jours, calibration guidée pH/EC/ORP/température, ports 12V, ATO, buzzer, multiprise appairée |
| **ReefControl-Power (RSPOWER6)** | ✅ | Contrôle par prise, modes marche/arrêt/programme/sonde, appareils liés, sonde de température locale ou lien ReefControl |
| **ReefControl-Power (RSPOWER8)** | 🧪 | Contrôle par prise, modes marche/arrêt/programme/sonde, appareils liés, sonde de température locale ou lien ReefControl |
| **ReefLed (G1)** | ✅ | Ciel avec soleil et lune, faisceau avec le programme du jour, curseurs intensité/couleur ou blanc/bleu, éditeur de programmes (kelvin ou blanc/bleu, nuages), mode météo, groupes avec lever décalé, acclimatation |
| **ReefLed (G2)** | 🧪 | Ciel avec soleil et lune, faisceau avec le programme du jour, curseurs intensité/couleur ou blanc/bleu, éditeur de programmes (kelvin ou blanc/bleu, nuages), mode météo, groupes avec lever décalé, acclimatation |
| **ReefWave (RSWAVE25/45)** | ✅ | Vue animée de la pompe, vitesse et direction, librairie de vagues, éditeur de programme par créneaux, groupes de pompes |
| **Aqua Medic EcoDrift / SmartDrift** | ✅ | Vitesse de la pompe sur l'image, défauts, pause nourrissage, éditeur de programme par créneaux |
| **Aqua Medic DC Runner (return, skimmer)** | ✅ | Vue pompe de remontée ou d'écumeur selon le rôle de l'intégration, vitesse, défauts, éditeur de programme par créneaux |
| **Aqua Medic Reefdoser EVO 3 / EVO 5** | ✅ | Même vue que la ReefDose : flacon de supplément et tuyau coloré par canal, niveau et jours restants, progression de la dose du jour, dosage manuel, éditeur du programme de doses, calibration, file des prochaines doses |
| **Aqua Medic Reefdoser EVO 1** | 🧪 | Même vue que la ReefDose : flacon de supplément et tuyau coloré par canal, niveau et jours restants, progression de la dose du jour, dosage manuel, éditeur du programme de doses, calibration, file des prochaines doses |
| **Chihiros dosing pumps (2 / 4 heads)** | ✅ | Même vue que la Reefdoser EVO, en Bluetooth via une intégration chihiros et ha-reeftank-component : supplément, éditeur de programme, dosage assisté, tâches d'entretien |
| **Seneye Reef / Home / Pond** | ✅ | Anneaux ou jauges pour la température, le pH, le NH3, l'O2 et la lumière, tendances, plages des paramètres d'eau, alimente les mesures de l'aquarium |
| **Energy Backup (reefbeatEnergyBackup)** | ✅ | Flux d'énergie du secteur, de la batterie et des pompes, dessinés avec Power Flow Card Plus |
| **VSON fish feeder (hacked, ESPHome)** | ✅ | Image vivante du distributeur, créneaux de nourrissage, alerte de réserve, nourrir maintenant |
| **Aquarium view (ha-reeftank-component)** | ✅ | La photo de votre bac avec appareils et entités en direct, l'eau teintée par vos lampes, poissons et coraux animés, éditeur de scène en sept onglets |

<!-- generated:card-devices:end -->

**Points forts ReefDose :**
- Carte 6 zones : config/WiFi, états, dosage manuel avec raccourcis, planification par tête avec progression circulaire, gestion des suppléments avec images de marques, et file d'attente des prochaines doses
- Support des flux d'amorçage et de calibration
- Fenêtres de régulation du dosage : dosage assisté, saumure avec son graphique de salinité
- Bibliothèque de suppléments avec images pour Red Sea, Tropic Marin, Quantum, ATI, Aqua Forest, et plus

**Points forts ReefMat :**
- Carte 7 zones avec fond animé qui change selon l'utilisation du rouleau (0%–100%)
- Infos en temps réel du rouleau : longueur restante, moyenne journalière, jours restants estimés
- Contrôles d'avance manuelle, automatique et programmée
- Affichage de l'état du capteur de niveau (connecté, déconnecté, encrassé)
- Graphiques de consommation hebdomadaire et mensuelle

**Vue aquarium :** une seconde carte, `custom:reef-aquarium-card`, montre une image vivante de votre bac. Elle a besoin de [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component).

**Installation :** Disponible directement dans la [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reef-card&category=plugin) — recherchez "reef-card".

**Configuration :** Sans le paramètre `device`, la carte détecte automatiquement tous les appareils ReefBeat et vous laisse choisir. Définissez le paramètre `device` pour forcer un appareil spécifique.

<!-- generated:card-videos:start -->

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=Qee5LH0T9wQ"><img src="https://img.youtube.com/vi/Qee5LH0T9wQ/0.jpg" alt="Démo ReefDose" width="300"/></a><br/><em>Démo ReefDose</em></td>
<td><a href="https://www.youtube.com/watch?v=yyNyUSitb1E"><img src="https://img.youtube.com/vi/yyNyUSitb1E/0.jpg" alt="Démo ReefMat" width="300"/></a><br/><em>Démo ReefMat</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=Xxv38OPqiGI"><img src="https://img.youtube.com/vi/Xxv38OPqiGI/0.jpg" alt="Démo ReefRun" width="300"/></a><br/><em>Démo ReefRun</em></td>
<td><a href="https://www.youtube.com/watch?v=Ko46fHonOP4"><img src="https://img.youtube.com/vi/Ko46fHonOP4/0.jpg" alt="Démo Maintenance" width="300"/></a><br/><em>Démo Maintenance</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=2R0DHp2eqT4"><img src="https://img.youtube.com/vi/2R0DHp2eqT4/0.jpg" alt="Démo ReefATO+" width="300"/></a><br/><em>Démo ReefATO+</em></td>
<td><a href="https://www.youtube.com/watch?v=voFobfc7Slk"><img src="https://img.youtube.com/vi/voFobfc7Slk/0.jpg" alt="Démo ReefControl & ReefControl-Power" width="300"/></a><br/><em>Démo ReefControl & ReefControl-Power</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=pA49z8QjTN4"><img src="https://img.youtube.com/vi/pA49z8QjTN4/0.jpg" alt="Démo ReefLed" width="300"/></a><br/><em>Démo ReefLed</em></td>
<td><a href="https://www.youtube.com/watch?v=sYVeE0zV3eo"><img src="https://img.youtube.com/vi/sYVeE0zV3eo/0.jpg" alt="Démo ReefWave" width="300"/></a><br/><em>Démo ReefWave</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Démo Aqua Medic" width="300"/></a><br/><em>Démo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Démo Reefdoser EVO" width="300"/></a><br/><em>Démo Reefdoser EVO</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=ZtYobmQZf9k"><img src="https://img.youtube.com/vi/ZtYobmQZf9k/0.jpg" alt="Démo vue aquarium" width="300"/></a><br/><em>Démo vue aquarium</em></td>
<td><a href="https://www.youtube.com/watch?v=MyXz5AVbtJI"><img src="https://img.youtube.com/vi/MyXz5AVbtJI/0.jpg" alt="Démo House View (vue 3D de la maison)" width="300"/></a><br/><em>Démo House View (vue 3D de la maison)</em></td>
</tr>
</table>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/assisted-dosing-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/assisted-dosing.mp4" type="video/mp4">
</video>
<figcaption><em>Dosage assisté : KH, iode et reef-colorimeter sur trois pompes doseuses</em></figcaption>
</figure>

<!-- generated:card-videos:end -->

---

## 🔌 Infrastructure

---

#### ⚡ [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup)

**Système autonome de secours batterie pour aquariums récifaux Red Sea.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Maintenez vos ReefWave, ReefRun et DC Skimmer en fonctionnement pendant les coupures de courant grâce à une batterie LiFePO₄ 24V, un Raspberry Pi et une dégradation intelligente des pompes.

<img src="https://github.com/Elwinmage/reefbeatEnergyBackup/raw/main/docs/images/power-flow-card.png" />

**Fonctionnalités clés :**
- **Monitoring batterie** via INA226 (I2C) + chargeur Victron BLE optionnel
- **Détection instantanée** des coupures via relais 230V sur GPIO
- **Dégradation progressive** des pompes — niveaux SoC calculés à partir d'une autonomie cible
- **Failover réseau 3 niveaux** — Ethernet → Wi-Fi → hotspot miroir autonome
- **Failover 4G/LTE** — notifications et accès cloud ReefBeat via modem USB ou tethering smartphone
- **Notifications push** via [ntfy.sh](https://ntfy.sh) (gratuit, sans compte)
- **Intégration Home Assistant** — auto-discovery MQTT, entité de mise à jour, blueprint de test batterie
- **Surveillance du mode Poseidon** — surveille le relais MQTT de ha-reefbeat-component et remet les appareils en mode normal quand il tombe
- **Mise à jour automatique** — vérifie GitHub, bouton "Installer" dans HA

**Niveaux matériels :**

| Niveau | Ce que vous obtenez | Budget |
|--------|-------------------|--------|
| **1 — Basique** | Batterie + câbles, secours passif | ~290 € |
| **2 — Normal** *(recommandé)* | + RPi + INA226 + relais, monitoring & automatisation | ~402 € |
| **3 — Avancé** | + Chargeur Victron BLE, disjoncteur connecté, modem 4G | ~664 € |

**Installation :**
```bash
curl -sL https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/install.sh | sudo bash
```

Un assistant interactif configure tout : scan des appareils, capacité batterie, niveaux SoC, MQTT, notifications, 4G, reboot programmé.

> Fonctionne seul ou en complément de [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) pour un setup récifal entièrement intégré.

---

<!-- generated:blueprints:start -->

#### 🐬 [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints)

**Blueprints d'automatisation pour tout l'écosystème.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-blueprints/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Vous prévient sur votre téléphone des entretiens en retard, trouvés via l'attribut commun `reef_role` pour couvrir toutes les intégrations, et des appareils devenus injoignables. Teste vos chauffages un par un, et vous avertit quand un relais est coupé alors que son appareil consomme encore. Huit langues, un bouton d'import par langue.

**Installation :** import depuis le dépôt, un bouton par langue.

<!-- generated:blueprints:end -->

---

<!-- generated:colorimeter:start -->

#### 🧪 [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter)

**Lit vos tests d'eau à la place de l'œil.**

🚧 **En cours de développement**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Une chambre imprimée en 3D et une carte ESP32-S3 avec caméra : la fiole est lue sous une lumière toujours identique, face à l'échelle de couleurs de son kit, photographiée une fois. Minuteries de réaction, reconnaissance du test à sa couleur, seul (écran et boutons), depuis sa propre page ou depuis Home Assistant. Chaque valeur est enregistrée dans ha-reeftank-component et revient avec sa tendance et la dose qu'une ReefDose (redsea), une Reefdoser EVO (aquamedic) ou une pompe Chihiros (reeftank) en dosage assisté en déduit : oui la règle sur la pompe, non la laisse en attente.

**Installation :** pièces imprimées, puis une image toute prête flashée depuis le navigateur (ESPHome) ; le guide, en huit langues, est dans le dépôt.

<!-- generated:colorimeter:end -->

---

<!-- generated:scrubber:start -->

#### 🫧 [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber)

**Remonte le pH du bac en retirant le CO₂ de l'air de l'écumeur.**

🚧 **En cours de développement**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)](https://github.com/Elwinmage/reef-co2-scrubber/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Un épurateur de CO₂ à recirculation (chaux sodée) imprimé en 3D : l'air du godet de l'écumeur repasse par la chaux sodée au lieu d'être rejeté dans la pièce. Avec son piège à eau et son suivi dans Home Assistant : usure de la chaux sodée vue par une caméra, débit d'air et niveau du piège, sa propre carte Lovelace et un blueprint pour les trois alertes.

**Installation :** pièces imprimées (STL et STEP), puis le firmware (MQTT ou ESPHome) ; le guide est en français et en anglais.

<!-- generated:scrubber:end -->

---

## 📐 Modèles 3D

### ReefRun DC Skimmer
#### 📦 [*Outil pour rotor d'écumeur DC Red Sea*](https://www.thingiverse.com/thing:7313258)




<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer id="aquarium-model"
                src="assets/models/redsea-key.glb"
                alt="Clé Red Sea 3D"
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
    console.log("Modèle chargé, dimensions détectées :", width, "x", height);
    if (width === 0 || height === 0) {
        modelViewer.style.width = "100%";
        modelViewer.style.height = "500px";
    }
  });
</script>

**Vidéo de démonstration :**
<video width="100%" height="auto" controls poster="assets/models/redsea-key.png" style="border-radius: 8px; margin: 20px 0; background: #000;">
  <source src="assets/videos/redsea_skimmer.webm" type="video/webm">
  Your browser does not support the video tag.
</video>


<!-- generated:skimmer-risers:start -->

#### 📦 [*Rehausseurs de pieds pour écumeur DC Red Sea*](https://www.thingiverse.com/thing:7420525)

Rehausseurs pour les pieds de l'écumeur DC Red Sea, pour régler sa hauteur dans la décante. Quatre versions : 80, 70, 60 et 50 mm.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-skimmer-risers.glb"
                alt="Rehausseurs de pieds pour écumeur DC Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

### Tests de l'eau

#### 📦 [*Rangement pour tests d'aquarium récifal Red Sea*](https://www.thingiverse.com/thing:7429899)

Un système de rangement pour les kits de test d'eau récifale Red Sea.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-tests-organizer.glb"
                alt="Rangement pour tests d'aquarium récifal Red Sea"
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

## 💬 Contact & Support

- **Questions et demandes de fonctionnalités :** ouvrez une discussion sur le projet concerné — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues) · [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber/issues)
- **Signalement de bugs :** ouvrez une issue sur ce même projet, avec les détails.
- **Soutenir le projet :** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
