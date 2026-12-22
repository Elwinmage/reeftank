#!/usr/bin/env python3
"""Generate the shared "Related projects" block in every README, every language.

One source, every README of the ten repositories (80 files). Blocks are delimited by ecosystem:start/end markers
so re-running updates them in place -- same convention as the
maintenance-section markers already used in ha-aquamedic-component.

Usage, from the directory holding every checkout side by side::

    python3 reeftank/scripts/gen_ecosystem.py

Edit PROJECTS and T here, never the generated blocks in the READMEs: a hand
edit in one file is exactly the drift this script exists to prevent.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# reeftank has no .gitignore: keep scripts/ free of __pycache__.
sys.dont_write_bytecode = True

from gen_flower import (  # noqa: E402
    PROJECTS,
    README_IMAGE,
    README_IMAGE_ALT,
    README_IMAGE_WIDTH,
)

RAW = "https://raw.githubusercontent.com/Elwinmage/{repo}/main/icon.png"
GH = "https://github.com/Elwinmage/{repo}"
SITE = "https://elwinmage.github.io/reeftank/"

# Icon size, and the width reserved for the column holding it.
#
# The table is emitted as HTML rather than markdown for this single reason: a
# markdown table sizes its columns from their content, which overrides the
# img width and shrinks the icons. Only a <th width> pins the column, and
# markdown has no way to express one.
#
# COLUMN_WIDTH must stay comfortably above ICON_WIDTH, or the column collapses
# back onto the image and the icons shrink again.
ICON_WIDTH = 64
COLUMN_WIDTH = "100px"

BLUEPRINT_BADGE = (
    "[![Open your Home Assistant instance and show the blueprint import dialog"
    " with a specific blueprint pre-filled.]"
    "(https://my.home-assistant.io/badges/blueprint_import.svg)]"
    "(https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url="
    "https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/"
    "heads/main/blueprints/automation/redsea_alerts.en.yaml)"
)

REPOS = [
    "ha-reefbeat-component",
    "ha-aquamedic-component",
    "ha-vson-component",
    "ha-reef-maintenance-component",
    "ha-reef-card",
    # After the card on purpose: its description reads "the four
    # integrations above", the device ones.
    "ha-reeftank-component",
    "reeftank-catalog",
    "reef-colorimeter",
    "reef-co2-scrubber",
    "ha-reef-blueprints",
    "reefbeatEnergyBackup",
]

EMOJI = {
    "ha-reefbeat-component": "🐠",
    "ha-aquamedic-component": "🌊",
    "ha-vson-component": "🐟",
    "ha-reef-maintenance-component": "🐙",
    "ha-reef-card": "🪸",
    "ha-reeftank-component": "🐟",
    "reeftank-catalog": "🐡",
    "ha-reef-blueprints": "🐬",
    "reefbeatEnergyBackup": "⚡",
    "reef-colorimeter": "🧪",
    "reef-co2-scrubber": "🫧",
}

# Projects not in service yet: their description opens with the 🚧 of the
# status legend. Remove a repository from here once it is used.
IN_DEVELOPMENT = ["reef-colorimeter", "reef-co2-scrubber"]

# --------------------------------------------------------------------------
# Translations. "d_<repo>" is the description cell for that project.
# --------------------------------------------------------------------------

T: dict[str, dict[str, str]] = {
    "en": {
        "title": "Related projects",
        "intro": (
            "The ReefTech projects fit together: the integrations bring your "
            "equipment into Home Assistant, the card displays and drives it, "
            "and the backup keeps it running through an outage. Each one also "
            "works on its own."
        ),
        "h_project": "Project",
        "h_what": "What it does",
        "h_with": "Works with",
        "this": "(this repository)",
        "footer": f"All of them are documented together on the [ReefTech project page]({SITE}).",
        "d_ha-reefbeat-component": (
            "Red Sea ReefBeat devices, controlled locally with no cloud: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun and ReefWave.<br />"
            "alert blueprint for abnormal modes, calibrations and low "
            "battery. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Aqua Medic pumps through the Gizwits cloud API: EcoDrift and "
            "SmartDrift wavemakers, DC Runner return and skimmer pumps, "
            "Reefdoser EVO 1, EVO 3 and EVO 5 dosing pumps."
        ),
        "d_ha-vson-component": (
            "VSON automatic fish feeders through the VSON cloud API: the WP8621 feeder (feed now, battery, low-food alert), plus generic detection of any other VSON device. The WP8621 can also run fully local on ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Cleaning and wear tracking for the equipment Home Assistant "
            "cannot talk to: flow pumps, return pumps, skimmers, media "
            "reactors, anything you service by hand."
        ),
        "d_ha-reef-card": (
            "Interactive graphical view of each device on your dashboard, and "
            "the only way to edit advanced schedules. Reads the three "
            "integrations above through the shared `reef_role` contract, with "
            "no card-side configuration. "
            "Also draws the power flows of reefbeatEnergyBackup."
            " Its aquarium card brings your tank to life with ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Automation blueprints shared by the whole ecosystem: overdue "
            "maintenance found through the `reef_role` contract, devices "
            "that went unreachable, a periodic heater test and a relay "
            "watch. Eight languages."
        ),
        "d_reefbeatEnergyBackup": (
            "Battery backup for power outages. A 24V LiFePO\u2084 pack driven "
            "by a Raspberry Pi, with pump speed degraded progressively "
            "according to the state of charge."
        ),
        "d_ha-reeftank-component": (
            "A living picture of your tank on the dashboard: your photo, lit by "
            "your real lamps, with animated fish and corals, and your devices "
            "and entities on it. Stores the aquariums and their livestock, "
            "records the feedings."
        ),
        "d_reeftank-catalog": (
            "Fish, corals and textures of the aquarium card, downloaded and "
            "kept up to date by ha-reeftank-component."
        ),
        "w_card_plus": "all four integrations, and ha-reeftank-component for the aquarium",
        "w_integrations": "all four integrations",
        "w_card": "ha-reef-card",
        "w_alone": "standalone, or alongside ha-reefbeat-component and ha-reef-card",
        "d_reef-colorimeter": (
            'A 3D-printed chamber and an ESP32-S3 camera that read colorimetric water tests (nitrate, nitrite, iodine...) in place of the eye, on its own or from Home Assistant. Values recorded in ha-reeftank-component, with their trend and the dose a ReefDose, Reefdoser EVO or Chihiros pump in assisted dosing proposes from them, applied after your yes.'
        ),
        "w_colorimeter": 'ha-reeftank-component, and ha-reefbeat-component or ha-aquamedic-component for assisted dosing (Red Sea, Aqua Medic)',
        "in_development": "In development",
        "d_reef-co2-scrubber": (
            "A 3D-printed recirculating CO₂ scrubber (soda lime): the air of the skimmer cup goes back through the soda lime instead of being released in the room. With its water trap and its monitoring in Home Assistant: soda lime usage seen by a camera, air flow and trap level, its own Lovelace card and a blueprint for the three alerts."
        ),
        "w_scrubber": "on its own: its Lovelace card and its blueprint come with it",
    },
    "fr": {
        "title": "Projets liés",
        "intro": (
            "Les projets ReefTech s'articulent entre eux : les intégrations "
            "font entrer votre matériel dans Home Assistant, la carte "
            "l'affiche et le pilote, et le secours le maintient en marche "
            "pendant une coupure. Chacun fonctionne aussi seul."
        ),
        "h_project": "Projet",
        "h_what": "Rôle",
        "h_with": "Fonctionne avec",
        "this": "(ce dépôt)",
        "footer": f"L'ensemble est documenté sur la [page du projet ReefTech]({SITE}).",
        "d_ha-reefbeat-component": (
            "Appareils Red Sea ReefBeat, pilotés en local sans cloud : "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun et ReefWave.<br />"
            "blueprint d'alertes pour les modes anormaux, les calibrations "
            "et les batteries faibles. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Pompes Aqua Medic via l'API cloud Gizwits : brasseurs EcoDrift et "
            "SmartDrift, pompes DC Runner de remontée et d'écumeur, pompes "
            "doseuses Reefdoser EVO 1, EVO 3 et EVO 5."
        ),
        "d_ha-vson-component": (
            "Distributeurs de nourriture VSON via l'API cloud VSON : le distributeur WP8621 (nourrir, batterie, alerte réserve basse) et la détection générique de tout autre appareil VSON. Le WP8621 peut aussi fonctionner 100 % en local sous ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Suivi du nettoyage et de l'usure du matériel que Home Assistant "
            "ne peut pas interroger : pompes de brassage, pompes de remontée, "
            "écumeurs, réacteurs, tout ce que vous entretenez à la main."
        ),
        "d_ha-reef-card": (
            "Vue graphique interactive de chaque appareil sur votre tableau de "
            "bord, et seul moyen d'éditer les programmes avancés. Lit les "
            "quatre intégrations ci-dessus via le contrat `reef_role` commun, "
            "sans configuration côté carte. "
            "Dessine aussi les flux d'énergie de reefbeatEnergyBackup."
            " Sa carte aquarium donne vie à votre bac avec ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Blueprints d'automatisation communs à tout l'écosystème : "
            "entretiens en retard trouvés via le contrat `reef_role`, "
            "appareils devenus injoignables, test périodique des chauffages "
            "et surveillance des relais. Huit langues."
        ),
        "d_reefbeatEnergyBackup": (
            "Secours sur batterie en cas de coupure. Pack 24V LiFePO\u2084 "
            "piloté par un Raspberry Pi, avec dégradation progressive de la "
            "vitesse des pompes selon l'état de charge."
        ),
        "d_ha-reeftank-component": (
            "Une image vivante de votre bac sur le tableau de bord : votre "
            "photo, éclairée par vos vraies lampes, avec des poissons et des "
            "coraux animés, et vos appareils et entités dessus. Stocke les "
            "aquariums et leur population, enregistre les nourrissages."
        ),
        "d_reeftank-catalog": (
            "Poissons, coraux et textures de la carte aquarium, téléchargés et "
            "tenus à jour par ha-reeftank-component."
        ),
        "w_card_plus": "les quatre intégrations, et ha-reeftank-component pour l'aquarium",
        "w_integrations": "les quatre intégrations",
        "w_card": "ha-reef-card",
        "w_alone": "seul, ou avec ha-reefbeat-component et ha-reef-card",
        "d_reef-colorimeter": (
            "Une chambre imprimée en 3D et une caméra ESP32-S3 qui lisent à la place de l'œil les tests d'eau colorimétriques (nitrate, nitrite, iode…), seules ou depuis Home Assistant. Valeurs enregistrées dans ha-reeftank-component, avec leur tendance et la dose qu'une ReefDose, une Reefdoser EVO ou une pompe Chihiros en dosage assisté en déduit, appliquée après votre accord."
        ),
        "w_colorimeter": 'ha-reeftank-component, et ha-reefbeat-component ou ha-aquamedic-component pour le dosage assisté (Red Sea, Aqua Medic)',
        "in_development": "En cours de développement",
        "d_reef-co2-scrubber": (
            "Un épurateur de CO₂ à recirculation (chaux sodée) imprimé en 3D : l'air du godet de l'écumeur repasse par la chaux sodée au lieu d'être rejeté dans la pièce. Avec son piège à eau et son suivi dans Home Assistant : usure de la chaux sodée vue par une caméra, débit d'air et niveau du piège, sa propre carte Lovelace et un blueprint pour les trois alertes."
        ),
        "w_scrubber": "seul : sa carte Lovelace et son blueprint sont fournis",
    },
    "de": {
        "title": "Verwandte Projekte",
        "intro": (
            "Die ReefTech-Projekte greifen ineinander: die Integrationen "
            "bringen Ihre Geräte in Home Assistant, die Karte zeigt und "
            "steuert sie, und das Backup hält sie bei einem Stromausfall am "
            "Laufen. Jedes funktioniert auch für sich allein."
        ),
        "h_project": "Projekt",
        "h_what": "Funktion",
        "h_with": "Arbeitet mit",
        "this": "(dieses Repository)",
        "footer": f"Alle zusammen sind auf der [ReefTech-Projektseite]({SITE}) dokumentiert.",
        "d_ha-reefbeat-component": (
            "Red Sea ReefBeat-Geräte, lokal gesteuert ohne Cloud: ReefATO+, "
            "ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, "
            "ReefRun und ReefWave.<br />"
            "Alarm-Blueprint für abweichende Modi, Kalibrierungen und "
            "niedrigen Akkustand. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Aqua Medic-Pumpen über die Gizwits-Cloud-API: EcoDrift- und "
            "SmartDrift-Strömungspumpen, DC Runner Rückförder- und "
            "Abschäumerpumpen, Reefdoser EVO 1, EVO 3 und EVO 5 "
            "Dosierpumpen."
        ),
        "d_ha-vson-component": (
            "VSON-Futterautomaten über die VSON-Cloud-API: der WP8621 (Füttern, Akku, Warnung bei wenig Futter) und generische Erkennung jedes anderen VSON-Geräts. Der WP8621 kann auch vollständig lokal mit ESPHome laufen."
        ),
        "d_ha-reef-maintenance-component": (
            "Reinigungs- und Verschleißverfolgung für Geräte, die Home "
            "Assistant nicht erreicht: Strömungspumpen, Rückförderpumpen, "
            "Abschäumer, Reaktoren, alles was von Hand gewartet wird."
        ),
        "d_ha-reef-card": (
            "Interaktive grafische Ansicht jedes Geräts auf Ihrem Dashboard "
            "und der einzige Weg, erweiterte Zeitpläne zu bearbeiten. Liest "
            "die vier Integrationen über den gemeinsamen `reef_role`-Vertrag, "
            "ohne Konfiguration auf Kartenseite. "
            "Zeichnet außerdem die Energieflüsse von reefbeatEnergyBackup."
            " Ihre Aquariumkarte erweckt Ihr Becken mit ha-reeftank-component zum Leben."
        ),
        "d_ha-reef-blueprints": (
            "Automatisierungs-Blueprints für das gesamte Ökosystem: "
            "überfällige Wartungen, über den `reef_role`-Vertrag gefunden, "
            "nicht mehr erreichbare Geräte, ein regelmäßiger Heizertest und "
            "eine Relaisüberwachung. Acht Sprachen."
        ),
        "d_reefbeatEnergyBackup": (
            "Batterie-Backup bei Stromausfall. Ein 24V LiFePO\u2084-Pack, "
            "gesteuert von einem Raspberry Pi, mit schrittweiser Reduzierung "
            "der Pumpendrehzahl je nach Ladezustand."
        ),
        "d_ha-reeftank-component": (
            "Ein lebendiges Bild Ihres Beckens auf dem Dashboard: Ihr Foto, "
            "beleuchtet von Ihren echten Lampen, mit animierten Fischen und "
            "Korallen und Ihren Geräten und Entitäten darauf. Speichert die "
            "Aquarien und ihren Besatz, protokolliert die Fütterungen."
        ),
        "d_reeftank-catalog": (
            "Fische, Korallen und Texturen der Aquariumkarte, von "
            "ha-reeftank-component heruntergeladen und aktuell gehalten."
        ),
        "w_card_plus": "alle vier Integrationen und ha-reeftank-component für das Aquarium",
        "w_integrations": "alle vier Integrationen",
        "w_card": "ha-reef-card",
        "w_alone": (
            "eigenständig oder zusammen mit ha-reefbeat-component und ha-reef-card"
        ),
        "d_reef-colorimeter": (
            'Eine 3D-gedruckte Kammer und eine ESP32-S3-Kamera, die kolorimetrische Wassertests (Nitrat, Nitrit, Iod…) anstelle des Auges lesen, allein oder aus Home Assistant. Die Werte werden in ha-reeftank-component gespeichert, mit ihrer Tendenz und der Dosis, die eine ReefDose, ein Reefdoser EVO oder eine Chihiros-Pumpe in assistierter Dosierung daraus vorschlägt, angewendet nach Ihrem Ja.'
        ),
        "w_colorimeter": 'ha-reeftank-component, und ha-reefbeat-component oder ha-aquamedic-component für die assistierte Dosierung (Red Sea, Aqua Medic)',
        "in_development": "In Entwicklung",
        "d_reef-co2-scrubber": (
            "Ein 3D-gedruckter CO₂-Abscheider im Umluftbetrieb (Atemkalk): Die Luft aus dem Abschäumertopf läuft wieder durch den Atemkalk, statt in den Raum zu entweichen. Mit Wasserabscheider und Überwachung in Home Assistant: Verbrauch des Atemkalks per Kamera, Luftstrom und Füllstand des Abscheiders, eigene Lovelace-Karte und ein Blueprint für die drei Warnungen."
        ),
        "w_scrubber": "eigenständig: Lovelace-Karte und Blueprint sind dabei",
    },
    "es": {
        "title": "Proyectos relacionados",
        "intro": (
            "Los proyectos ReefTech encajan entre sí: las integraciones traen "
            "tu equipo a Home Assistant, la tarjeta lo muestra y lo controla, "
            "y el respaldo lo mantiene en marcha durante un corte. Cada uno "
            "funciona también por su cuenta."
        ),
        "h_project": "Proyecto",
        "h_what": "Función",
        "h_with": "Funciona con",
        "this": "(este repositorio)",
        "footer": f"Todos están documentados juntos en la [página del proyecto ReefTech]({SITE}).",
        "d_ha-reefbeat-component": (
            "Dispositivos Red Sea ReefBeat, controlados localmente sin cloud: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun y ReefWave.<br />"
            "blueprint de alertas para modos anómalos, calibraciones y "
            "batería baja. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Bombas Aqua Medic a través de la API cloud Gizwits: bombas de "
            "movimiento EcoDrift y SmartDrift, bombas DC Runner de retorno y "
            "de skimmer, bombas dosificadoras Reefdoser EVO 1, EVO 3 y EVO 5."
        ),
        "d_ha-vson-component": (
            "Comederos automáticos VSON a través de la API cloud VSON: el comedero WP8621 (alimentar, batería, aviso de poca comida) y detección genérica de cualquier otro dispositivo VSON. El WP8621 también puede funcionar totalmente local con ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Seguimiento de limpieza y desgaste del equipo que Home Assistant "
            "no puede consultar: bombas de movimiento, bombas de retorno, "
            "skimmers, reactores, todo lo que mantienes a mano."
        ),
        "d_ha-reef-card": (
            "Vista gráfica interactiva de cada dispositivo en tu panel, y la "
            "única forma de editar programaciones avanzadas. Lee las tres "
            "integraciones mediante el contrato `reef_role` común, sin "
            "configuración del lado de la tarjeta. "
            "También dibuja los flujos de energía de reefbeatEnergyBackup."
            " Su tarjeta de acuario da vida a su acuario con ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Blueprints de automatización comunes a todo el ecosistema: "
            "mantenimientos vencidos encontrados por el contrato `reef_role`, "
            "dispositivos que dejaron de responder, una prueba periódica de "
            "calentadores y una vigilancia de relés. Ocho idiomas."
        ),
        "d_reefbeatEnergyBackup": (
            "Respaldo por batería ante cortes de luz. Un pack 24V LiFePO\u2084 "
            "gobernado por una Raspberry Pi, con degradación progresiva de la "
            "velocidad de las bombas según el estado de carga."
        ),
        "d_ha-reeftank-component": (
            "Una imagen viva de su acuario en el panel: su foto, iluminada por "
            "sus lámparas reales, con peces y corales animados, y sus "
            "dispositivos y entidades encima. Guarda los acuarios y su fauna, "
            "registra las alimentaciones."
        ),
        "d_reeftank-catalog": (
            "Peces, corales y texturas de la tarjeta de acuario, descargados y "
            "mantenidos al día por ha-reeftank-component."
        ),
        "w_card_plus": "las cuatro integraciones, y ha-reeftank-component para el acuario",
        "w_integrations": "las cuatro integraciones",
        "w_card": "ha-reef-card",
        "w_alone": "por su cuenta, o junto a ha-reefbeat-component y ha-reef-card",
        "d_reef-colorimeter": (
            'Una cámara impresa en 3D y una cámara ESP32-S3 que leen en lugar del ojo los tests colorimétricos del agua (nitrato, nitrito, yodo…), solas o desde Home Assistant. Valores registrados en ha-reeftank-component, con su tendencia y la dosis que una ReefDose, una Reefdoser EVO o una bomba Chihiros en dosificación asistida propone a partir de ellos, aplicada tras su sí.'
        ),
        "w_colorimeter": 'ha-reeftank-component, y ha-reefbeat-component o ha-aquamedic-component para la dosificación asistida (Red Sea, Aqua Medic)',
        "in_development": "En desarrollo",
        "d_reef-co2-scrubber": (
            "Un depurador de CO₂ con recirculación (cal sodada) impreso en 3D: el aire del vaso del skimmer vuelve a pasar por la cal sodada en lugar de salir a la habitación. Con su trampa de agua y su seguimiento en Home Assistant: desgaste de la cal sodada visto por una cámara, caudal de aire y nivel de la trampa, su propia tarjeta Lovelace y un blueprint para las tres alertas."
        ),
        "w_scrubber": "por su cuenta: incluye su tarjeta Lovelace y su blueprint",
    },
    "it": {
        "title": "Progetti correlati",
        "intro": (
            "I progetti ReefTech si incastrano tra loro: le integrazioni "
            "portano la tua attrezzatura in Home Assistant, la scheda la "
            "mostra e la pilota, e il backup la mantiene in funzione durante "
            "un blackout. Ognuno funziona anche da solo."
        ),
        "h_project": "Progetto",
        "h_what": "Ruolo",
        "h_with": "Funziona con",
        "this": "(questo repository)",
        "footer": f"Sono tutti documentati insieme sulla [pagina del progetto ReefTech]({SITE}).",
        "d_ha-reefbeat-component": (
            "Dispositivi Red Sea ReefBeat, pilotati in locale senza cloud: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun e ReefWave.<br />"
            "blueprint di allerta per modalità anomale, calibrazioni e "
            "batteria scarica. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Pompe Aqua Medic tramite l'API cloud Gizwits: pompe di movimento "
            "EcoDrift e SmartDrift, pompe DC Runner di risalita e dello "
            "schiumatoio, pompe dosometriche Reefdoser EVO 1, EVO 3 ed EVO 5."
        ),
        "d_ha-vson-component": (
            "Alimentatori automatici VSON tramite l'API cloud VSON: l'alimentatore WP8621 (alimenta, batteria, avviso cibo scarso) e rilevamento generico di qualsiasi altro dispositivo VSON. Il WP8621 può anche funzionare totalmente in locale con ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Tracciamento di pulizia e usura per l'attrezzatura che Home "
            "Assistant non può interrogare: pompe di movimento, pompe di "
            "risalita, schiumatoi, reattori, tutto ciò che curi a mano."
        ),
        "d_ha-reef-card": (
            "Vista grafica interattiva di ogni dispositivo sulla tua "
            "dashboard, e unico modo per modificare le programmazioni "
            "avanzate. Legge le quattro integrazioni tramite il contratto "
            "`reef_role` comune, senza configurazione lato scheda. "
            "Disegna anche i flussi di energia di reefbeatEnergyBackup."
            " La sua scheda acquario dà vita alla vostra vasca con ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Blueprint di automazione comuni a tutto l'ecosistema: "
            "manutenzioni scadute trovate tramite il contratto `reef_role`, "
            "dispositivi diventati irraggiungibili, un test periodico dei "
            "riscaldatori e una sorveglianza dei relè. Otto lingue."
        ),
        "d_reefbeatEnergyBackup": (
            "Backup a batteria in caso di blackout. Un pacco 24V LiFePO\u2084 "
            "gestito da un Raspberry Pi, con degrado progressivo della "
            "velocità delle pompe in base allo stato di carica."
        ),
        "d_ha-reeftank-component": (
            "Un'immagine viva della vostra vasca sulla plancia: la vostra foto, "
            "illuminata dalle vostre vere lampade, con pesci e coralli animati, "
            "e sopra i vostri dispositivi ed entità. Conserva gli acquari e la "
            "loro fauna, registra le alimentazioni."
        ),
        "d_reeftank-catalog": (
            "Pesci, coralli e texture della scheda acquario, scaricati e tenuti "
            "aggiornati da ha-reeftank-component."
        ),
        "w_card_plus": (
            "tutte e quattro le integrazioni, e ha-reeftank-component per l'acquario"
        ),
        "w_integrations": "tutte e quattro le integrazioni",
        "w_card": "ha-reef-card",
        "w_alone": "da solo, o insieme a ha-reefbeat-component e ha-reef-card",
        "d_reef-colorimeter": (
            "Una camera stampata in 3D e una fotocamera ESP32-S3 che leggono al posto dell'occhio i test colorimetrici dell'acqua (nitrato, nitrito, iodio…), da sole o da Home Assistant. Valori registrati in ha-reeftank-component, con la loro tendenza e la dose che una ReefDose, una Reefdoser EVO o una pompa Chihiros in dosaggio assistito ne ricava, applicata dopo il vostro sì."
        ),
        "w_colorimeter": 'ha-reeftank-component, e ha-reefbeat-component o ha-aquamedic-component per il dosaggio assistito (Red Sea, Aqua Medic)',
        "in_development": "In fase di sviluppo",
        "d_reef-co2-scrubber": (
            "Uno scrubber di CO₂ a ricircolo (calce sodata) stampato in 3D: l'aria del bicchiere dello schiumatoio ripassa nella calce sodata invece di uscire nella stanza. Con la sua trappola per l'acqua e il monitoraggio in Home Assistant: consumo della calce sodata visto da una fotocamera, flusso d'aria e livello della trappola, la sua scheda Lovelace e un blueprint per i tre avvisi."
        ),
        "w_scrubber": "da solo: scheda Lovelace e blueprint sono inclusi",
    },
    "nl": {
        "title": "Verwante projecten",
        "intro": (
            "De ReefTech-projecten grijpen in elkaar: de integraties brengen uw "
            "apparatuur in Home Assistant, de kaart toont en bedient ze, en de "
            "back-up houdt alles draaiend tijdens een stroomuitval. Elk werkt "
            "ook op zichzelf."
        ),
        "h_project": "Project",
        "h_what": "Rol",
        "h_with": "Werkt samen met",
        "this": "(deze repository)",
        "footer": f"Alles staat samen gedocumenteerd op de [ReefTech-projectpagina]({SITE}).",
        "d_ha-reefbeat-component": (
            "Red Sea ReefBeat-apparaten, lokaal aangestuurd zonder cloud: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun en ReefWave.<br />"
            "blueprint met meldingen voor afwijkende modi, kalibraties en "
            "lage accu. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Aqua Medic-pompen via de Gizwits-cloud-API: EcoDrift- en "
            "SmartDrift-stromingspompen, DC Runner opvoer- en "
            "afschuimerpompen, Reefdoser EVO 1, EVO 3 en EVO 5 doseerpompen."
        ),
        "d_ha-vson-component": (
            "VSON automatische voederautomaten via de VSON-cloud-API: de WP8621-voederautomaat (voeren, accu, waarschuwing bij weinig voer) en generieke detectie van elk ander VSON-apparaat. De WP8621 kan ook volledig lokaal draaien op ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Schoonmaak- en slijtageopvolging voor apparatuur die Home "
            "Assistant niet kan uitlezen: stromingspompen, opvoerpompen, "
            "eiwitafschuimers, reactoren, alles wat u met de hand onderhoudt."
        ),
        "d_ha-reef-card": (
            "Interactieve grafische weergave van elk apparaat op uw dashboard, "
            "en de enige manier om geavanceerde schema's te bewerken. Leest de "
            "drie integraties via het gedeelde `reef_role`-contract, zonder "
            "configuratie aan de kaartzijde. "
            "Tekent ook de energiestromen van reefbeatEnergyBackup."
            " De aquariumkaart brengt uw bak tot leven met ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Automatiserings-blueprints voor het hele ecosysteem: achterstallig "
            "onderhoud gevonden via het `reef_role`-contract, apparaten die "
            "onbereikbaar zijn geworden, een periodieke verwarmertest en "
            "relaisbewaking. Acht talen."
        ),
        "d_reefbeatEnergyBackup": (
            "Accuback-up bij stroomuitval. Een 24V LiFePO\u2084-pakket "
            "aangestuurd door een Raspberry Pi, met de pompsnelheid die "
            "geleidelijk zakt met de laadtoestand."
        ),
        "d_ha-reeftank-component": (
            "Een levend beeld van uw bak op het dashboard: uw foto, verlicht "
            "door uw echte lampen, met geanimeerde vissen en koralen, en uw "
            "apparaten en entiteiten erop. Bewaart de aquaria en hun bezetting, "
            "legt de voederingen vast."
        ),
        "d_reeftank-catalog": (
            "Vissen, koralen en texturen van de aquariumkaart, gedownload en "
            "bijgehouden door ha-reeftank-component."
        ),
        "w_card_plus": (
            "alle vier de integraties, en ha-reeftank-component voor het aquarium"
        ),
        "w_integrations": "alle vier de integraties",
        "w_card": "ha-reef-card",
        "w_alone": "zelfstandig, of samen met ha-reefbeat-component en ha-reef-card",
        "d_reef-colorimeter": (
            'Een 3D-geprinte kamer en een ESP32-S3-camera die colorimetrische watertests (nitraat, nitriet, jodium…) lezen in plaats van het oog, zelfstandig of vanuit Home Assistant. Waarden vastgelegd in ha-reeftank-component, met hun trend en de dosis die een ReefDose, Reefdoser EVO of Chihiros-pomp in geassisteerd doseren ervan voorstelt, toegepast na uw ja.'
        ),
        "w_colorimeter": 'ha-reeftank-component, en ha-reefbeat-component of ha-aquamedic-component voor geassisteerd doseren (Red Sea, Aqua Medic)',
        "in_development": "In ontwikkeling",
        "d_reef-co2-scrubber": (
            "Een 3D-geprinte CO₂-scrubber met recirculatie (natronkalk): de lucht uit de beker van de afschuimer gaat weer door de natronkalk in plaats van de kamer in. Met een waterafscheider en opvolging in Home Assistant: verbruik van de natronkalk gezien door een camera, luchtstroom en niveau van de afscheider, een eigen Lovelace-kaart en een blueprint voor de drie meldingen."
        ),
        "w_scrubber": "zelfstandig: de Lovelace-kaart en de blueprint zitten erbij",
    },
    "pl": {
        "title": "Powiązane projekty",
        "intro": (
            "Projekty ReefTech uzupełniają się: integracje wprowadzają sprzęt "
            "do Home Assistant, karta go wyświetla i steruje nim, a zasilanie "
            "awaryjne utrzymuje go w ruchu podczas przerwy w zasilaniu. Każdy "
            "działa również samodzielnie."
        ),
        "h_project": "Projekt",
        "h_what": "Rola",
        "h_with": "Współpracuje z",
        "this": "(to repozytorium)",
        "footer": f"Wszystkie są udokumentowane razem na [stronie projektu ReefTech]({SITE}).",
        "d_ha-reefbeat-component": (
            "Urządzenia Red Sea ReefBeat, sterowane lokalnie bez chmury: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun i ReefWave.<br />"
            "blueprint alertów dla nietypowych trybów, kalibracji i "
            "niskiego poziomu baterii. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Pompy Aqua Medic przez chmurowe API Gizwits: pompy cyrkulacyjne "
            "EcoDrift i SmartDrift, pompy DC Runner obiegowe i do odpieniacza, "
            "pompy dozujące Reefdoser EVO 1, EVO 3 i EVO 5."
        ),
        "d_ha-vson-component": (
            "Automatyczne karmniki VSON przez chmurowe API VSON: karmnik WP8621 (karmienie, bateria, alert niskiego poziomu karmy) i generyczne wykrywanie dowolnego innego urządzenia VSON. WP8621 może też działać w pełni lokalnie na ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Śledzenie czyszczenia i zużycia sprzętu, do którego Home "
            "Assistant nie ma dostępu: pompy cyrkulacyjne, pompy obiegowe, "
            "odpieniacze, reaktory, wszystko co obsługujesz ręcznie."
        ),
        "d_ha-reef-card": (
            "Interaktywny widok graficzny każdego urządzenia na pulpicie i "
            "jedyny sposób edycji zaawansowanych harmonogramów. Odczytuje trzy "
            "integracje przez wspólny kontrakt `reef_role`, bez konfiguracji "
            "po stronie karty. "
            "Rysuje też przepływy energii z reefbeatEnergyBackup."
            " Jej karta akwarium ożywia Twój zbiornik dzięki ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Blueprinty automatyzacji wspólne dla całego ekosystemu: zaległe "
            "konserwacje znajdowane przez kontrakt `reef_role`, urządzenia, "
            "które przestały odpowiadać, okresowy test grzałek i nadzór "
            "przekaźników. Osiem języków."
        ),
        "d_reefbeatEnergyBackup": (
            "Zasilanie awaryjne na wypadek przerw w zasilaniu. Pakiet 24V "
            "LiFePO\u2084 sterowany przez Raspberry Pi, ze stopniowym "
            "obniżaniem prędkości pomp zależnie od stanu naładowania."
        ),
        "d_ha-reeftank-component": (
            "Żywy obraz Twojego zbiornika na pulpicie: Twoje zdjęcie, "
            "oświetlone prawdziwymi lampami, z animowanymi rybami i koralowcami "
            "oraz Twoimi urządzeniami i encjami. Przechowuje akwaria i ich "
            "obsadę, rejestruje karmienia."
        ),
        "d_reeftank-catalog": (
            "Ryby, koralowce i tekstury karty akwarium, pobierane i "
            "aktualizowane przez ha-reeftank-component."
        ),
        "w_card_plus": "wszystkie cztery integracje oraz ha-reeftank-component dla akwarium",
        "w_integrations": "wszystkie cztery integracje",
        "w_card": "ha-reef-card",
        "w_alone": "samodzielnie lub razem z ha-reefbeat-component i ha-reef-card",
        "d_reef-colorimeter": (
            'Komora wydrukowana w 3D i kamera ESP32-S3, które zamiast oka odczytują kolorymetryczne testy wody (azotany, azotyny, jod…), samodzielnie lub z Home Assistant. Wartości zapisywane w ha-reeftank-component, z trendem i dawką, którą proponuje z nich ReefDose, Reefdoser EVO lub pompa Chihiros w dozowaniu wspomaganym, stosowaną po twoim „tak”.'
        ),
        "w_colorimeter": 'ha-reeftank-component, oraz ha-reefbeat-component lub ha-aquamedic-component do dozowania wspomaganego (Red Sea, Aqua Medic)',
        "in_development": "W trakcie tworzenia",
        "d_reef-co2-scrubber": (
            "Wydrukowany w 3D pochłaniacz CO₂ z recyrkulacją (wapno sodowane): powietrze z kubka odpieniacza wraca przez wapno sodowane, zamiast trafiać do pokoju. Z łapaczem wody i nadzorem w Home Assistant: zużycie wapna sodowanego widziane przez kamerę, przepływ powietrza i poziom łapacza, własna karta Lovelace i blueprint trzech alertów."
        ),
        "w_scrubber": "samodzielnie: karta Lovelace i blueprint są w zestawie",
    },
    "pt": {
        "title": "Projetos relacionados",
        "intro": (
            "Os projetos ReefTech encaixam-se entre si: as integrações trazem "
            "o seu equipamento para o Home Assistant, o cartão mostra-o e "
            "comanda-o, e o backup mantém-no a funcionar durante um corte. "
            "Cada um funciona também sozinho."
        ),
        "h_project": "Projeto",
        "h_what": "Função",
        "h_with": "Funciona com",
        "this": "(este repositório)",
        "footer": f"Estão todos documentados em conjunto na [página do projeto ReefTech]({SITE}).",
        "d_ha-reefbeat-component": (
            "Aparelhos Red Sea ReefBeat, comandados localmente sem cloud: "
            "ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, "
            "ReefMat, ReefRun e ReefWave.<br />"
            "blueprint de alertas para modos anómalos, calibrações e "
            "bateria fraca. " + BLUEPRINT_BADGE
        ),
        "d_ha-aquamedic-component": (
            "Bombas Aqua Medic através da API cloud Gizwits: bombas de "
            "circulação EcoDrift e SmartDrift, bombas DC Runner de retorno e "
            "do escumador, bombas doseadoras Reefdoser EVO 1, EVO 3 e EVO 5."
        ),
        "d_ha-vson-component": (
            "Alimentadores automáticos VSON através da API cloud VSON: o alimentador WP8621 (alimentar, bateria, aviso de pouca comida) e deteção genérica de qualquer outro dispositivo VSON. O WP8621 também pode funcionar totalmente local com ESPHome."
        ),
        "d_ha-reef-maintenance-component": (
            "Acompanhamento da limpeza e do desgaste do equipamento que o Home "
            "Assistant não consegue interrogar: bombas de circulação, bombas "
            "de retorno, escumadores, reatores, tudo o que trata à mão."
        ),
        "d_ha-reef-card": (
            "Vista gráfica interativa de cada aparelho no seu painel, e a "
            "única forma de editar os programas avançados. Lê as três "
            "integrações através do contrato `reef_role` comum, sem "
            "configuração do lado do cartão. "
            "Desenha também os fluxos de energia do reefbeatEnergyBackup."
            " O seu cartão de aquário dá vida ao seu aquário com o ha-reeftank-component."
        ),
        "d_ha-reef-blueprints": (
            "Blueprints de automação comuns a todo o ecossistema: "
            "manutenções em atraso encontradas pelo contrato `reef_role`, "
            "aparelhos que ficaram inacessíveis, um teste periódico dos "
            "aquecedores e uma vigilância dos relés. Oito idiomas."
        ),
        "d_reefbeatEnergyBackup": (
            "Backup por bateria em caso de corte. Um pack 24V LiFePO\u2084 "
            "comandado por um Raspberry Pi, com degradação progressiva da "
            "velocidade das bombas conforme o estado de carga."
        ),
        "d_ha-reeftank-component": (
            "Uma imagem viva do seu aquário no painel: a sua foto, iluminada "
            "pelas suas lâmpadas reais, com peixes e corais animados, e os seus "
            "dispositivos e entidades. Guarda os aquários e a sua fauna, "
            "regista as alimentações."
        ),
        "d_reeftank-catalog": (
            "Peixes, corais e texturas do cartão de aquário, transferidos e "
            "mantidos atualizados pelo ha-reeftank-component."
        ),
        "w_card_plus": "as quatro integrações, e o ha-reeftank-component para o aquário",
        "w_integrations": "as quatro integrações",
        "w_card": "ha-reef-card",
        "w_alone": "sozinho, ou a par do ha-reefbeat-component e do ha-reef-card",
        "d_reef-colorimeter": (
            'Uma câmara impressa em 3D e uma câmara ESP32-S3 que leem no lugar do olho os testes colorimétricos da água (nitrato, nitrito, iodo…), sozinhas ou a partir do Home Assistant. Valores registados no ha-reeftank-component, com a sua tendência e a dose que uma ReefDose, um Reefdoser EVO ou uma bomba Chihiros em doseamento assistido propõe a partir deles, aplicada depois do seu sim.'
        ),
        "w_colorimeter": 'ha-reeftank-component, e ha-reefbeat-component ou ha-aquamedic-component para o doseamento assistido (Red Sea, Aqua Medic)',
        "in_development": "Em desenvolvimento",
        "d_reef-co2-scrubber": (
            "Um depurador de CO₂ com recirculação (cal sodada) impresso em 3D: o ar do copo do escumador volta a passar pela cal sodada em vez de sair para a divisão. Com o seu coletor de água e o seu acompanhamento no Home Assistant: consumo da cal sodada visto por uma câmara, fluxo de ar e nível do coletor, o seu próprio cartão Lovelace e um blueprint para os três alertas."
        ),
        "w_scrubber": "sozinho: o cartão Lovelace e o blueprint vêm incluídos",
    },
}

WORKS_WITH = {
    "ha-reefbeat-component": "w_card",
    "ha-reef-blueprints": "w_integrations",
    "ha-aquamedic-component": "w_card",
    "ha-vson-component": "w_card",
    "ha-reef-maintenance-component": "w_card",
    "ha-reef-card": "w_card_plus",
    "ha-reeftank-component": "w_card",
    "reeftank-catalog": "w_reeftank",
    "reefbeatEnergyBackup": "w_alone",
    "reef-colorimeter": "w_colorimeter",
    "reef-co2-scrubber": "w_scrubber",
}

for _texts in T.values():
    _texts.setdefault("w_reeftank", "ha-reeftank-component")

START = "<!-- ecosystem:start -->"
END = "<!-- ecosystem:end -->"

# Anchors for files that carry no section yet: the block is inserted before
# the named heading.
ANCHORS = {
    ("ha-aquamedic-component", "en"): "## Supported Devices",
    ("ha-aquamedic-component", "fr"): "## Appareils compatibles",
    ("ha-aquamedic-component", "de"): "## Unterstützte Geräte",
    ("ha-aquamedic-component", "es"): "## Dispositivos compatibles",
    ("ha-aquamedic-component", "it"): "## Dispositivi supportati",
    ("ha-aquamedic-component", "nl"): "## Ondersteunde apparaten",
    ("ha-aquamedic-component", "pl"): "## Obsługiwane urządzenia",
    ("ha-aquamedic-component", "pt"): "## Dispositivos suportados",
    ("ha-reef-blueprints", "en"): "## Why a separate repository",
    ("ha-reef-blueprints", "fr"): "## Pourquoi un dépôt séparé",
    ("ha-reef-blueprints", "de"): "## Warum ein eigenes Repository",
    ("ha-reef-blueprints", "es"): "## Por qué un repositorio aparte",
    ("ha-reef-blueprints", "it"): "## Perché un repository separato",
    ("ha-reef-blueprints", "nl"): "## Waarom een aparte repository",
    ("ha-reef-blueprints", "pl"): "## Dlaczego osobne repozytorium",
    ("ha-reef-blueprints", "pt"): "## Porquê um repositório separado",
    ("ha-reef-maintenance-component", "en"): "## With ha-reef-card",
    ("ha-reef-maintenance-component", "fr"): "## Avec ha-reef-card",
    ("ha-reef-maintenance-component", "de"): "## Mit ha-reef-card",
    ("ha-reef-maintenance-component", "es"): "## Con ha-reef-card",
    ("ha-reef-maintenance-component", "it"): "## Con ha-reef-card",
    ("ha-reef-maintenance-component", "nl"): "## Met ha-reef-card",
    ("ha-reef-maintenance-component", "pl"): "## Z ha-reef-card",
    ("ha-reef-maintenance-component", "pt"): "## Com o ha-reef-card",
    ("ha-reeftank-component", "en"): "## Features",
    ("ha-reeftank-component", "fr"): "## Fonctionnalités",
    ("ha-reeftank-component", "de"): "## Funktionen",
    ("ha-reeftank-component", "es"): "## Funciones",
    ("ha-reeftank-component", "it"): "## Funzionalità",
    ("ha-reeftank-component", "nl"): "## Functies",
    ("ha-reeftank-component", "pl"): "## Funkcje",
    ("ha-reeftank-component", "pt"): "## Funcionalidades",
    ("reeftank-catalog", "en"): "## Contents",
    ("reefbeatEnergyBackup", "en"): "## \u26a1 Features",
    ("reefbeatEnergyBackup", "fr"): "## \u26a1 Fonctionnalités",
}

# Hand-written sections to delete: they duplicate the generated block under a
# different heading, so the marker-based replacement never finds them.
LEGACY_HEADINGS = [
    "## 🔗 Related projects",
    "## 🔗 Projets liés",
]


def targets() -> list[tuple[Path, str, str]]:
    """Every file to write, as (path, repo, language)."""
    out: list[tuple[Path, str, str]] = [
        (Path(f"{repo}/README.md"), repo, "en") for repo in REPOS
    ]
    for repo in [
        "ha-reefbeat-component",
        "ha-reef-card",
        "ha-aquamedic-component",
        "ha-vson-component",
        "ha-reef-maintenance-component",
        "ha-reef-blueprints",
        "ha-reeftank-component",
        "reef-colorimeter",
        "reef-co2-scrubber",
    ]:
        for lang in ["fr", "de", "es", "it", "nl", "pl", "pt"]:
            out.append((Path(f"{repo}/doc/{lang}/README.{lang}.md"), repo, lang))
    # The energy backup and the catalog keep their translations next to the
    # English README.
    for repo in ["reefbeatEnergyBackup", "reeftank-catalog"]:
        for lang in ["fr", "de", "es", "it", "nl", "pl", "pt"]:
            out.append((Path(f"{repo}/README.{lang}.md"), repo, lang))
    return out


def md_to_html(text: str) -> str:
    """Convert the inline markdown used in the cells to HTML.

    GitHub does not process markdown inside an HTML block, so a cell written
    as markdown would render its asterisks and brackets literally.
    """
    # Badge: a linked image, [![alt](src)](href). Must run before the plain
    # link rule, which would otherwise match its inner part.
    text = re.sub(
        r"\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)",
        r'<a href="\3"><img src="\2" alt="\1" /></a>',
        text,
    )
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def build_block(current: str, lang: str) -> str:
    """Render the block for one repo in one language."""
    t = T[lang]
    lines = [
        START,
        "",
        f"## {t['title']}",
        "",
        t["intro"],
        "",
        f'<p align="center"><a href="{SITE}"><img src="{README_IMAGE}"'
        f' width="{README_IMAGE_WIDTH}" alt="{README_IMAGE_ALT}" /></a></p>',
        "",
        "<table>",
        "  <tr>",
        f'    <th width="{COLUMN_WIDTH}"></th>',
        f"    <th>{t['h_project']}</th>",
        f"    <th>{t['h_what']}</th>",
        f"    <th>{t['h_with']}</th>",
        "  </tr>",
    ]

    for repo in REPOS:
        icon = (
            f'<img src="{RAW.format(repo=repo)}" width="{ICON_WIDTH}" alt="{repo}" />'
        )
        if repo == current:
            emoji = EMOJI.get(repo, "")
            label = f"{emoji}<br /><b>{repo}</b><br /><i>{t['this']}</i>"
        else:
            emoji = EMOJI.get(repo, "")
            label = f'{emoji}<br /><a href="{GH.format(repo=repo)}"><b>{repo}</b></a>'
        what = t["d_" + repo]
        if repo in IN_DEVELOPMENT:
            what = f"🚧 **{t['in_development']}.** {what}"
        lines += [
            "  <tr>",
            f"    <td>{icon}</td>",
            f"    <td>{label}</td>",
            f"    <td>{md_to_html(what)}</td>",
            f"    <td>{md_to_html(t[WORKS_WITH[repo]])}</td>",
            "  </tr>",
        ]

    lines += ["</table>", "", t["footer"], "", END]
    return "\n".join(lines)


def drop_legacy(text: str) -> str:
    """Remove a hand-written duplicate left under another heading."""
    for heading in LEGACY_HEADINGS:
        while heading in text:
            start = text.index(heading)
            after = text[start + len(heading) :]
            nxt = re.search(r"^#{1,3} ", after, re.MULTILINE)
            end = start + len(heading) + (nxt.start() if nxt else len(after))
            text = text[:start] + text[end:]
    return text


def apply(path: Path, repo: str, lang: str) -> str:
    """Insert or refresh the block in one README."""
    text = drop_legacy(path.read_text(encoding="utf-8"))
    block = build_block(repo, lang)

    if START in text:
        pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
        return pattern.sub(lambda _: block, text, count=1)

    # Hand-written section under the localised heading: replace it whole, up
    # to the next heading of the same or higher level.
    heading = f"## {T[lang]['title']}"
    if heading in text:
        start = text.index(heading)
        after = text[start + len(heading) :]
        nxt = re.search(r"^#{1,2} ", after, re.MULTILINE)
        end = start + len(heading) + (nxt.start() if nxt else len(after))
        return text[:start] + block + "\n\n" + text[end:]

    anchor = ANCHORS.get((repo, lang))
    if anchor is None or anchor not in text:
        raise SystemExit(f"{path}: no marker, no section, and no usable anchor")
    return text.replace(anchor, block + "\n\n" + anchor, 1)


def main() -> None:
    if set(REPOS) != set(PROJECTS):
        raise SystemExit("REPOS here and PROJECTS in gen_flower.py differ")
    for path, repo, lang in targets():
        if not path.exists():
            print("skipped (missing)", path)
            continue
        path.write_text(apply(path, repo, lang), encoding="utf-8")
        print("updated", path)


if __name__ == "__main__":
    sys.exit(main())
