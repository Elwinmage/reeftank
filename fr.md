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

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Une chambre imprimée en 3D et une carte ESP32-S3 avec caméra : la fiole est lue sous une lumière toujours identique, face à l'échelle de couleurs de son kit, photographiée une fois. Minuteries de réaction, reconnaissance du test à sa couleur, seul (écran et boutons), depuis sa propre page ou depuis Home Assistant. Chaque valeur est enregistrée dans ha-reeftank-component et revient avec sa tendance et la dose qu'une ReefDose (redsea) ou une Reefdoser EVO (aquamedic) en dosage assisté en déduit : oui la règle sur la pompe, non la laisse en attente.

**Installation :** pièces imprimées, puis une image toute prête flashée depuis le navigateur (ESPHome) ; le guide, en huit langues, est dans le dépôt.

<!-- generated:colorimeter:end -->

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

- **Questions et demandes de fonctionnalités :** ouvrez une discussion sur le projet concerné — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues)
- **Signalement de bugs :** ouvrez une issue sur ce même projet, avec les détails.
- **Soutenir le projet :** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
