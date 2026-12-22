#!/usr/bin/env python3
"""Rebuild the structured parts of the reeftank site, in every language.

Usage, from the directory holding every checkout side by side::

    python3 reeftank/scripts/gen_site.py

What it owns:
  * the three top-level sections (Integrations / Cards / Infrastructure)
  * the project flower at the top of the page, from gen_flower.py
  * the ha-reef-maintenance-component section, which did not exist
  * the ha-reeftank-component section (with its catalog)
  * the reef-colorimeter section, after the blueprints
  * the reef-co2-scrubber section, after the colorimeter
  * the 3D models listed after the impeller tool (MODELS)
  * the device tables of the three integrations and of the card
  * the status legend, normalised on the one used by the READMEs
  * the contact section, which used to send every project's users to the
    ha-reefbeat-component tracker
  * the demo video links at the top of the ha-reef-card device pages
    (doc/*/<device>*.md), from CARD_VIDEOS: publishing a video is one id set
    there
  * the demo video gallery of the READMEs (every language) of ha-reef-card,
    ha-reefbeat-component and ha-aquamedic-component, from README_VIDEOS

Device statuses come from STATUS_* below and must match the compatibility
tables in the READMEs; that divergence between site and repos is the reason
this script exists. Prose outside the generated blocks is left untouched.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# reeftank has no .gitignore: keep scripts/ free of __pycache__.
sys.dont_write_bytecode = True

from gen_flower import site_html as flower_html  # noqa: E402

LANGS = ["en", "fr", "de", "es", "it", "pl", "pt"]
PAGES = {lang: ("index.md" if lang == "en" else f"{lang}.md") for lang in LANGS}
# The READMEs exist in Dutch as well; the site has no Dutch page yet.
README_LANGS = [*LANGS, "nl"]

# --------------------------------------------------------------------------
# Statuses. Single source for the site; keep in sync with the README tables.
# --------------------------------------------------------------------------

OK, WIP, UNTESTED, NO = "ok", "wip", "untested", "no"

# ha-reefbeat-component, per model group.
BEAT_DEVICES = [
    ("ReefATO+", "RSATO+", OK),
    ("ReefControl", "RSCONTROLPRO", OK),
    ("ReefControl", "RSCONTROLLITE", UNTESTED),
    ("ReefControl-Power", "RSPOWER6", OK),
    ("ReefControl-Power", "RSPOWER8", UNTESTED),
    ("ReefDose", "RSDOSE2, RSDOSE4", OK),
    ("ReefLed", "G1 (RSLED50/90/160), G2 (RSLED60/115)", OK),
    ("ReefLed", "G2 (RSLED170)", UNTESTED),
    ("ReefMat", "RSMAT250, RSMAT500, RSMAT1200", OK),
    ("ReefRun", "RSRUN", OK),
    ("ReefWave", "RSWAVE25, RSWAVE45", OK),
]

# ha-aquamedic-component.
AQUA_DEVICES = [
    ("EcoDrift / SmartDrift x.1 / x.3", "wavemaker", OK),
    ("DC Runner x.1 / x.2 / x.3", "return", OK),
    ("DC Runner", "skimmer", OK),
    ("Reefdoser EVO 3 / EVO 5", "doser", OK),
    ("Reefdoser EVO 1", "doser", UNTESTED),
]

# ha-vson-component (cloud). The hacked, local ESPHome feeder is listed in
# CARD_DEVICES; here is the cloud integration.
VSON_DEVICES = [
    ("WP8621 automatic fish feeder", "variants N/E/H/F/B/P/A/C", OK),
    ("Any other VSON device", "detected", UNTESTED),
]

# One-line intro of the VSON integration section, per language. Kept out of
# T so adding a project needs no new key in every block.
VSON_INTRO = {
    "en": "VSON automatic fish feeders in Home Assistant through the VSON cloud API. The WP8621 feeder can also run **fully local** by reflashing it with [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — same board, no cloud.",
    "fr": "Distributeurs de nourriture VSON dans Home Assistant via l'API cloud VSON. Le distributeur WP8621 peut aussi fonctionner **100 % en local** en le reflashant avec [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — même carte, sans cloud.",
    "de": "VSON-Futterautomaten in Home Assistant über die VSON-Cloud-API. Der WP8621 kann auch **vollständig lokal** laufen, indem man ihn mit [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) neu flasht — gleiche Platine, keine Cloud.",
    "es": "Comederos automáticos VSON en Home Assistant a través de la API cloud VSON. El comedero WP8621 también puede funcionar **totalmente en local** reflasheándolo con [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — la misma placa, sin cloud.",
    "it": "Alimentatori automatici VSON in Home Assistant tramite l'API cloud VSON. L'alimentatore WP8621 può anche funzionare **totalmente in locale** riflashandolo con [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — stessa scheda, senza cloud.",
    "pl": "Automatyczne karmniki VSON w Home Assistant przez chmurowe API VSON. Karmnik WP8621 może też działać **w pełni lokalnie** po przeflashowaniu go na [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — ta sama płytka, bez chmury.",
    "pt": "Alimentadores automáticos VSON no Home Assistant através da API cloud VSON. O alimentador WP8621 também pode funcionar **totalmente local** reflashando-o com [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — a mesma placa, sem cloud.",
}

# ha-reef-card. Highlights are per language, see CARD_HIGHLIGHTS.
CARD_DEVICES = [
    ("ReefDose (RSDOSE2/4)", OK, "dose"),
    ("ReefMat (RSMAT250/500/1200)", OK, "mat"),
    ("ReefRun (RSRUN)", OK, "run"),
    ("ReefATO+", OK, "ato"),
    ("ReefControl (RSCONTROLPRO)", OK, "control"),
    ("ReefControl (RSCONTROLLITE)", UNTESTED, "control"),
    ("ReefControl-Power (RSPOWER6)", OK, "power"),
    ("ReefControl-Power (RSPOWER8)", UNTESTED, "power"),
    ("ReefLed (G1)", OK, "led"),
    ("ReefLed (G2)", UNTESTED, "led"),
    ("ReefWave (RSWAVE25/45)", OK, "wave"),
    ("Aqua Medic EcoDrift / SmartDrift", OK, "drift"),
    ("Aqua Medic DC Runner (return, skimmer)", OK, "runner"),
    ("Aqua Medic Reefdoser EVO 3 / EVO 5", OK, "evo"),
    ("Aqua Medic Reefdoser EVO 1", UNTESTED, "evo"),
    ("Chihiros dosing pumps (2 / 4 heads)", OK, "chihiros"),
    ("Seneye Reef / Home / Pond", OK, "seneye"),
    ("Energy Backup (reefbeatEnergyBackup)", OK, "backup"),
    ("VSON fish feeder (hacked, ESPHome)", OK, "feeder"),
    ("Aquarium view (ha-reeftank-component)", OK, "aquarium"),
]

VOTE = "https://github.com/Elwinmage/ha-reef-card/discussions/22"
DISCUSS = "https://github.com/Elwinmage/{repo}/discussions"
ISSUES = "https://github.com/Elwinmage/{repo}/issues"

# --------------------------------------------------------------------------
# Translations
# --------------------------------------------------------------------------

T: dict[str, dict[str, str]] = {
    "en": {
        "integrations": "Integrations",
        "cards": "Cards",
        "infrastructure": "Infrastructure",
        "legend": "✅ Supported &nbsp;|&nbsp; 🚧 In progress &nbsp;|&nbsp; 🧪 Untested (may work) &nbsp;|&nbsp; ❌ Not yet supported",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Supported devices:**",
        "device": "Device",
        "models": "Models",
        "status": "Status",
        "highlights": "Highlights",
        "pump": "Pump",
        "wavemaker": "wavemaker",
        "return": "return pump",
        "skimmer": "skimmer pump",
        "doser": "dosing pump",
        "vote": f"[Vote for priority]({VOTE})",
        "ask": "Ask for it",
        "maint_title": "Maintenance tracking for equipment Home Assistant cannot reach.",
        "maint_intro": (
            "Flow pumps, return pumps, skimmers, media reactors — anything you "
            "service by hand. One config entry per brand, one device per piece "
            "of equipment, four entities per task: a button that records the "
            "job, a number for the interval, a switch to mute alerts and a date "
            "to backdate the last intervention."
        ),
        "maint_features": "**Key features:**",
        "maint_f1": "Presets for Tunze, Jebao and generic gear, with manufacturer intervals where one is published",
        "maint_f2": "A shared library of 22 tasks, translated in 8 languages",
        "maint_f3": 'Backdating, so a new piece of equipment does not start from "never done"',
        "maint_f4": "`reef_maintenance.reset` service — stick an NFC tag on the pump and scan it when you are done",
        "maint_f5": "Same `reef_role` contract as the connected integrations, so tasks land in the card's maintenance view",
        "install": "**Installation:**",
        "maint_install": "Search for \"reef-maintenance\" in *Settings > Marketplace*.",
        "tank_title": "A living picture of your aquarium on the dashboard.",
        "tank_intro": "The integration behind the aquarium card of ha-reef-card: your photo, the water lit by your real lamps, animated fish and corals, and your devices and entities on it. It stores the aquariums, their pictures and their livestock, and records the feedings.",
        "tank_f1": "Outline the water, the sand and the rocks on your own photo — or draw the tank with rock and sand textures",
        "tank_f2": "Fish that shoal, cruise, crawl on the sand or peek out of their burrow, and hide behind the rocks at night",
        "tank_f3": "Water tinted by your lamps (ReefLED or any light), corals swaying with the pumps",
        "tank_f4": "Feedings recorded from feeders, shortcuts or a service; fish and coral counts as sensors; pH and ORP watched against the tank's own history",
        "tank_f5": "Species from the [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), kept up to date automatically",
        "tank_f6": "Marine, freshwater or brackish tank: the editor only offers the species living in your water",
        "tank_f7": "Water tests (KH, Ca, Mg, NO3, PO4…) recorded from the card or a service and kept as sensors, one per parameter",
        "tank_f8": "Your aquarium shown live on its tank in the 3D view of your house, with [House View](https://github.com/Elwinmage/ha-house-view-component) ([video](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Search for \"ReefTank\" in *Settings > Marketplace*, and install ha-reef-card for the card.",
        "contact_title": "💬 Contact & Support",
        "contact_q": "**Questions and feature requests:** open a discussion on the project concerned —",
        "contact_b": "**Bug reports:** open an issue on that same project, with the details.",
        "contact_s": "**Support the project:**",
    },
    "fr": {
        "integrations": "Intégrations",
        "cards": "Cartes",
        "infrastructure": "Infrastructure",
        "legend": "✅ Supporté &nbsp;|&nbsp; 🚧 En cours &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Appareils supportés :**",
        "device": "Appareil",
        "models": "Modèles",
        "status": "Statut",
        "highlights": "Points forts",
        "pump": "Pompe",
        "wavemaker": "brassage",
        "return": "pompe de remontée",
        "skimmer": "pompe d'écumeur",
        "doser": "pompe doseuse",
        "vote": f"[Voter pour la priorité]({VOTE})",
        "ask": "Demandez-le",
        "maint_title": "Suivi de maintenance pour le matériel que Home Assistant ne voit pas.",
        "maint_intro": (
            "Pompes de brassage, pompes de remontée, écumeurs, réacteurs — tout "
            "ce que vous entretenez à la main. Une entrée par marque, un "
            "appareil par équipement, quatre entités par tâche : un bouton qui "
            "enregistre l'intervention, un nombre pour l'intervalle, un "
            "interrupteur pour couper les alertes et une date pour antidater la "
            "dernière intervention."
        ),
        "maint_features": "**Fonctions principales :**",
        "maint_f1": "Préréglages Tunze, Jebao et matériel générique, avec les intervalles du fabricant quand il en publie",
        "maint_f2": "Une bibliothèque commune de 22 tâches, traduite en 8 langues",
        "maint_f3": "Antidatage, pour qu'un nouvel équipement ne démarre pas à « jamais fait »",
        "maint_f4": "Service `reef_maintenance.reset` — collez un tag NFC sur la pompe et scannez-le une fois le travail terminé",
        "maint_f5": "Même contrat `reef_role` que les intégrations connectées : les tâches arrivent dans la vue maintenance de la carte",
        "install": "**Installation :**",
        "maint_install": "Cherchez \"reef-maintenance\" dans *Paramètres > Marketplace*.",
        "tank_title": "Une image vivante de votre aquarium sur le tableau de bord.",
        "tank_intro": "L'intégration derrière la carte aquarium de ha-reef-card : votre photo, l'eau éclairée par vos vraies lampes, des poissons et des coraux animés, et vos appareils et entités dessus. Elle stocke les aquariums, leurs images et leur population, et enregistre les nourrissages.",
        "tank_f1": "Détourez l'eau, le sable et les roches sur votre propre photo — ou dessinez le bac avec des textures de roche et de sable",
        "tank_f2": "Des poissons en banc, en pleine eau, sur le sable ou qui sortent la tête de leur terrier, et se cachent derrière les roches la nuit",
        "tank_f3": "L'eau teintée par vos lampes (ReefLED ou n'importe quelle lumière), des coraux qui ondulent avec les pompes",
        "tank_f4": "Nourrissages enregistrés depuis les nourrisseurs, les raccourcis ou un service ; nombre de poissons et de coraux en capteurs; pH et ORP surveillés par rapport à l'historique du bac",
        "tank_f5": "Espèces du [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), tenues à jour automatiquement",
        "tank_f6": "Bac marin, d'eau douce ou saumâtre : l'éditeur ne propose que les espèces qui vivent dans votre eau",
        "tank_f7": "Tests d'eau (KH, Ca, Mg, NO3, PO4…) saisis depuis la carte ou par un service et gardés en capteurs, un par paramètre",
        "tank_f8": "Votre aquarium affiché en direct sur son bac dans la vue 3D de votre maison, avec [House View](https://github.com/Elwinmage/ha-house-view-component) ([vidéo](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Cherchez \"ReefTank\" dans *Paramètres > Marketplace*, et installez ha-reef-card pour la carte.",
        "contact_title": "💬 Contact & Support",
        "contact_q": "**Questions et demandes de fonctionnalités :** ouvrez une discussion sur le projet concerné —",
        "contact_b": "**Signalement de bugs :** ouvrez une issue sur ce même projet, avec les détails.",
        "contact_s": "**Soutenir le projet :**",
    },
    "de": {
        "integrations": "Integrationen",
        "cards": "Karten",
        "infrastructure": "Infrastruktur",
        "legend": "✅ Unterstützt &nbsp;|&nbsp; 🚧 In Arbeit &nbsp;|&nbsp; 🧪 Ungetestet (könnte funktionieren) &nbsp;|&nbsp; ❌ Noch nicht unterstützt",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Unterstützte Geräte:**",
        "device": "Gerät",
        "models": "Modelle",
        "status": "Status",
        "highlights": "Highlights",
        "pump": "Pumpe",
        "wavemaker": "Strömungspumpe",
        "return": "Rückförderpumpe",
        "skimmer": "Abschäumerpumpe",
        "doser": "Dosierpumpe",
        "vote": f"[Für Priorität abstimmen]({VOTE})",
        "ask": "Anfragen",
        "maint_title": "Wartungsverfolgung für Geräte, die Home Assistant nicht erreicht.",
        "maint_intro": (
            "Strömungspumpen, Rückförderpumpen, Abschäumer, Reaktoren — alles, "
            "was Sie von Hand warten. Ein Eintrag pro Marke, ein Gerät pro "
            "Ausrüstung, vier Entitäten pro Aufgabe: eine Schaltfläche, die die "
            "Arbeit protokolliert, eine Zahl für das Intervall, ein Schalter zum "
            "Stummschalten der Hinweise und ein Datum, um die letzte Wartung "
            "rückwirkend einzutragen."
        ),
        "maint_features": "**Hauptfunktionen:**",
        "maint_f1": "Voreinstellungen für Tunze, Jebao und generische Geräte, mit Herstellerintervallen wo veröffentlicht",
        "maint_f2": "Eine gemeinsame Bibliothek mit 22 Aufgaben, in 8 Sprachen übersetzt",
        "maint_f3": 'Rückdatierung, damit ein neues Gerät nicht bei „nie gemacht" beginnt',
        "maint_f4": "Dienst `reef_maintenance.reset` — NFC-Tag an die Pumpe kleben und nach getaner Arbeit scannen",
        "maint_f5": "Gleicher `reef_role`-Vertrag wie die verbundenen Integrationen: die Aufgaben erscheinen in der Wartungsansicht der Karte",
        "install": "**Installation:**",
        "maint_install": "Suchen Sie in *Einstellungen > Marketplace* nach \"reef-maintenance\".",
        "tank_title": "Ein lebendiges Bild Ihres Aquariums auf dem Dashboard.",
        "tank_intro": "Die Integration hinter der Aquariumkarte von ha-reef-card: Ihr Foto, das Wasser beleuchtet von Ihren echten Lampen, animierte Fische und Korallen und Ihre Geräte und Entitäten darauf. Sie speichert die Aquarien, ihre Bilder und ihren Besatz und protokolliert die Fütterungen.",
        "tank_f1": "Wasser, Sand und Steine auf Ihrem eigenen Foto umranden — oder das Becken mit Stein- und Sandtexturen zeichnen",
        "tank_f2": "Fische im Schwarm, im Freiwasser, auf dem Sand oder aus ihrer Höhle schauend, die sich nachts hinter den Steinen verstecken",
        "tank_f3": "Wasser in der Farbe Ihrer Lampen (ReefLED oder jedes Licht), Korallen, die sich mit den Pumpen wiegen",
        "tank_f4": "Fütterungen von Futterautomaten, Kurzbefehlen oder einem Dienst; Fisch- und Korallenzahl als Sensoren; pH und ORP werden mit dem eigenen Verlauf des Beckens verglichen",
        "tank_f5": "Arten aus dem [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), automatisch aktuell gehalten",
        "tank_f6": "Meerwasser-, Süßwasser- oder Brackwasserbecken: Der Editor bietet nur die Arten an, die in Ihrem Wasser leben",
        "tank_f7": "Wassertests (KH, Ca, Mg, NO3, PO4…) über die Karte oder einen Dienst erfasst und als Sensoren aufbewahrt, einer pro Parameter",
        "tank_f8": "Ihr Aquarium live an seinem Platz in der 3D-Ansicht Ihres Hauses, mit [House View](https://github.com/Elwinmage/ha-house-view-component) ([Video](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Suchen Sie in *Einstellungen > Marketplace* nach \"ReefTank\" und installieren Sie ha-reef-card für die Karte.",
        "contact_title": "💬 Kontakt & Support",
        "contact_q": "**Fragen und Funktionswünsche:** eröffnen Sie eine Diskussion im betreffenden Projekt —",
        "contact_b": "**Fehlerberichte:** eröffnen Sie ein Issue im selben Projekt, mit den Details.",
        "contact_s": "**Projekt unterstützen:**",
    },
    "es": {
        "integrations": "Integraciones",
        "cards": "Tarjetas",
        "infrastructure": "Infraestructura",
        "legend": "✅ Soportado &nbsp;|&nbsp; 🚧 En curso &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no soportado",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Dispositivos soportados:**",
        "device": "Dispositivo",
        "models": "Modelos",
        "status": "Estado",
        "highlights": "Puntos fuertes",
        "pump": "Bomba",
        "wavemaker": "de movimiento",
        "return": "bomba de retorno",
        "skimmer": "bomba de skimmer",
        "doser": "bomba dosificadora",
        "vote": f"[Votar por prioridad]({VOTE})",
        "ask": "Solicitarlo",
        "maint_title": "Seguimiento de mantenimiento para equipos que Home Assistant no alcanza.",
        "maint_intro": (
            "Bombas de movimiento, bombas de retorno, skimmers, reactores — todo "
            "lo que limpia a mano. Una entrada por marca, un dispositivo por "
            "equipo, cuatro entidades por tarea: un botón que registra el "
            "trabajo, un número para el intervalo, un interruptor para silenciar "
            "los avisos y una fecha para retrodatar la última intervención."
        ),
        "maint_features": "**Funciones principales:**",
        "maint_f1": "Preajustes para Tunze, Jebao y equipos genéricos, con los intervalos del fabricante cuando los publica",
        "maint_f2": "Una biblioteca común de 22 tareas, traducida a 8 idiomas",
        "maint_f3": "Retrodatación, para que un equipo nuevo no empiece en «nunca hecho»",
        "maint_f4": "Servicio `reef_maintenance.reset` — pegue una etiqueta NFC en la bomba y escanéela al terminar",
        "maint_f5": "Mismo contrato `reef_role` que las integraciones conectadas: las tareas aparecen en la vista de mantenimiento de la tarjeta",
        "install": "**Instalación:**",
        "maint_install": "Busque \"reef-maintenance\" en *Ajustes > Marketplace*.",
        "tank_title": "Una imagen viva de su acuario en el panel.",
        "tank_intro": "La integración detrás de la tarjeta de acuario de ha-reef-card: su foto, el agua iluminada por sus lámparas reales, peces y corales animados, y sus dispositivos y entidades encima. Guarda los acuarios, sus imágenes y su fauna, y registra las alimentaciones.",
        "tank_f1": "Contornee el agua, la arena y las rocas en su propia foto — o dibuje el acuario con texturas de roca y arena",
        "tank_f2": "Peces en cardumen, en aguas abiertas, sobre la arena o asomando de su madriguera, que se esconden tras las rocas de noche",
        "tank_f3": "Agua teñida por sus lámparas (ReefLED o cualquier luz), corales que se mecen con las bombas",
        "tank_f4": "Alimentaciones registradas desde comederos, atajos o un servicio; número de peces y corales como sensores; pH y ORP vigilados frente al propio historial del acuario",
        "tank_f5": "Especies del [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), actualizadas automáticamente",
        "tank_f6": "Acuario marino, de agua dulce o salobre: el editor solo ofrece las especies que viven en su agua",
        "tank_f7": "Pruebas de agua (KH, Ca, Mg, NO3, PO4…) registradas desde la tarjeta o con un servicio y guardadas como sensores, uno por parámetro",
        "tank_f8": "Su acuario mostrado en directo en su sitio en la vista 3D de su casa, con [House View](https://github.com/Elwinmage/ha-house-view-component) ([vídeo](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Busque \"ReefTank\" en *Ajustes > Marketplace*, e instale ha-reef-card para la tarjeta.",
        "contact_title": "💬 Contacto y soporte",
        "contact_q": "**Preguntas y peticiones de funciones:** abra una discusión en el proyecto correspondiente —",
        "contact_b": "**Informes de errores:** abra una issue en ese mismo proyecto, con los detalles.",
        "contact_s": "**Apoyar el proyecto:**",
    },
    "it": {
        "integrations": "Integrazioni",
        "cards": "Schede",
        "infrastructure": "Infrastruttura",
        "legend": "✅ Supportato &nbsp;|&nbsp; 🚧 In corso &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Dispositivi supportati:**",
        "device": "Dispositivo",
        "models": "Modelli",
        "status": "Stato",
        "highlights": "Punti di forza",
        "pump": "Pompa",
        "wavemaker": "di movimento",
        "return": "pompa di risalita",
        "skimmer": "pompa dello schiumatoio",
        "doser": "pompa dosometrica",
        "vote": f"[Vota per la priorità]({VOTE})",
        "ask": "Richiedilo",
        "maint_title": "Tracciamento della manutenzione per le apparecchiature che Home Assistant non raggiunge.",
        "maint_intro": (
            "Pompe di movimento, pompe di risalita, schiumatoi, reattori — tutto "
            "ciò che pulite a mano. Una voce per marca, un dispositivo per "
            "apparecchiatura, quattro entità per attività: un pulsante che "
            "registra il lavoro, un numero per l'intervallo, un interruttore per "
            "silenziare gli avvisi e una data per retrodatare l'ultimo intervento."
        ),
        "maint_features": "**Funzioni principali:**",
        "maint_f1": "Preset per Tunze, Jebao e apparecchiature generiche, con gli intervalli del produttore quando pubblicati",
        "maint_f2": "Una libreria comune di 22 attività, tradotta in 8 lingue",
        "maint_f3": "Retrodatazione, così una nuova apparecchiatura non parte da «mai fatto»",
        "maint_f4": "Servizio `reef_maintenance.reset` — attaccate un tag NFC sulla pompa e scansionatelo a lavoro finito",
        "maint_f5": "Stesso contratto `reef_role` delle integrazioni connesse: le attività compaiono nella vista manutenzione della scheda",
        "install": "**Installazione:**",
        "maint_install": "Cercate \"reef-maintenance\" in *Impostazioni > Marketplace*.",
        "tank_title": "Un'immagine viva del vostro acquario sulla plancia.",
        "tank_intro": "L'integrazione dietro la scheda acquario di ha-reef-card: la vostra foto, l'acqua illuminata dalle vostre vere lampade, pesci e coralli animati, e sopra i vostri dispositivi ed entità. Conserva gli acquari, le loro immagini e la loro fauna, e registra le alimentazioni.",
        "tank_f1": "Contornate l'acqua, la sabbia e le rocce sulla vostra foto — o disegnate la vasca con texture di roccia e sabbia",
        "tank_f2": "Pesci in banco, in acque libere, sulla sabbia o che spuntano dalla tana, e di notte si nascondono dietro le rocce",
        "tank_f3": "Acqua tinta dalle vostre lampade (ReefLED o qualsiasi luce), coralli che ondeggiano con le pompe",
        "tank_f4": "Alimentazioni registrate da alimentatori, scorciatoie o un servizio; numero di pesci e coralli come sensori; pH e ORP sorvegliati rispetto alla cronologia della vasca",
        "tank_f5": "Specie dal [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), aggiornate automaticamente",
        "tank_f6": "Vasca marina, d'acqua dolce o salmastra: l'editor propone solo le specie che vivono nella vostra acqua",
        "tank_f7": "Test dell'acqua (KH, Ca, Mg, NO3, PO4…) registrati dalla scheda o con un servizio e conservati come sensori, uno per parametro",
        "tank_f8": "Il vostro acquario mostrato dal vivo al suo posto nella vista 3D della vostra casa, con [House View](https://github.com/Elwinmage/ha-house-view-component) ([video](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Cercate \"ReefTank\" in *Impostazioni > Marketplace*, e installate ha-reef-card per la scheda.",
        "contact_title": "💬 Contatti e supporto",
        "contact_q": "**Domande e richieste di funzionalità:** aprite una discussione sul progetto interessato —",
        "contact_b": "**Segnalazione bug:** aprite una issue sullo stesso progetto, con i dettagli.",
        "contact_s": "**Sostieni il progetto:**",
    },
    "pl": {
        "integrations": "Integracje",
        "cards": "Karty",
        "infrastructure": "Infrastruktura",
        "legend": "✅ Wspierane &nbsp;|&nbsp; 🚧 W trakcie &nbsp;|&nbsp; 🧪 Nieprzetestowane (może działać) &nbsp;|&nbsp; ❌ Jeszcze niewspierane",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Obsługiwane urządzenia:**",
        "device": "Urządzenie",
        "models": "Modele",
        "status": "Status",
        "highlights": "Najważniejsze",
        "pump": "Pompa",
        "wavemaker": "cyrkulacyjna",
        "return": "pompa obiegowa",
        "skimmer": "pompa odpieniacza",
        "doser": "pompa dozująca",
        "vote": f"[Zagłosuj na priorytet]({VOTE})",
        "ask": "Poproś o to",
        "maint_title": "Śledzenie konserwacji sprzętu, do którego Home Assistant nie ma dostępu.",
        "maint_intro": (
            "Pompy cyrkulacyjne, pompy obiegowe, odpieniacze, reaktory — "
            "wszystko, co czyścisz ręcznie. Jeden wpis na markę, jedno "
            "urządzenie na sprzęt, cztery encje na zadanie: przycisk "
            "rejestrujący wykonanie, liczba dla interwału, przełącznik "
            "wyciszający powiadomienia i data do wstecznego wpisania ostatniej "
            "obsługi."
        ),
        "maint_features": "**Główne funkcje:**",
        "maint_f1": "Ustawienia wstępne dla Tunze, Jebao i sprzętu generycznego, z interwałami producenta tam, gdzie są publikowane",
        "maint_f2": "Wspólna biblioteka 22 zadań, przetłumaczona na 8 języków",
        "maint_f3": 'Wsteczne datowanie, aby nowy sprzęt nie zaczynał od „nigdy nie wykonano"',
        "maint_f4": "Usługa `reef_maintenance.reset` — przyklej tag NFC na pompie i zeskanuj go po zakończeniu",
        "maint_f5": "Ten sam kontrakt `reef_role` co integracje podłączone: zadania trafiają do widoku konserwacji karty",
        "install": "**Instalacja:**",
        "maint_install": "Wyszukaj \"reef-maintenance\" w *Ustawienia > Marketplace*.",
        "tank_title": "Żywy obraz Twojego akwarium na pulpicie.",
        "tank_intro": "Integracja stojąca za kartą akwarium z ha-reef-card: Twoje zdjęcie, woda oświetlona prawdziwymi lampami, animowane ryby i koralowce oraz Twoje urządzenia i encje. Przechowuje akwaria, ich zdjęcia i obsadę oraz rejestruje karmienia.",
        "tank_f1": "Obrysuj wodę, piasek i skały na własnym zdjęciu — lub narysuj zbiornik z teksturami skał i piasku",
        "tank_f2": "Ryby w ławicy, w otwartej wodzie, na piasku lub wyglądające z norki, nocą chowające się za skałami",
        "tank_f3": "Woda zabarwiona przez Twoje lampy (ReefLED lub dowolne światło), koralowce falujące z pompami",
        "tank_f4": "Karmienia z karmników, skrótów lub usługi; liczba ryb i koralowców jako sensory; pH i ORP porównywane z własną historią akwarium",
        "tank_f5": "Gatunki z [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), aktualizowane automatycznie",
        "tank_f6": "Akwarium morskie, słodkowodne lub słonawe: edytor proponuje tylko gatunki żyjące w Twojej wodzie",
        "tank_f7": "Testy wody (KH, Ca, Mg, NO3, PO4…) zapisywane z karty lub przez usługę i przechowywane jako czujniki, po jednym na parametr",
        "tank_f8": "Twoje akwarium pokazane na żywo na swoim miejscu w widoku 3D Twojego domu, z [House View](https://github.com/Elwinmage/ha-house-view-component) ([film](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Wyszukaj \"ReefTank\" w *Ustawienia > Marketplace* i zainstaluj ha-reef-card dla karty.",
        "contact_title": "💬 Kontakt i wsparcie",
        "contact_q": "**Pytania i propozycje funkcji:** otwórz dyskusję w odpowiednim projekcie —",
        "contact_b": "**Zgłoszenia błędów:** otwórz issue w tym samym projekcie, ze szczegółami.",
        "contact_s": "**Wesprzyj projekt:**",
    },
    "pt": {
        "integrations": "Integrações",
        "cards": "Cartões",
        "infrastructure": "Infraestrutura",
        "legend": "✅ Suportado &nbsp;|&nbsp; 🚧 Em curso &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado",
        "ok": "✅",
        "wip": "🚧",
        "untested": "🧪",
        "no": "❌",
        "supported_devices": "**Dispositivos suportados:**",
        "device": "Aparelho",
        "models": "Modelos",
        "status": "Estado",
        "highlights": "Pontos fortes",
        "pump": "Bomba",
        "wavemaker": "de circulação",
        "return": "bomba de retorno",
        "skimmer": "bomba do escumador",
        "doser": "bomba doseadora",
        "vote": f"[Votar na prioridade]({VOTE})",
        "ask": "Peça-o",
        "maint_title": "Acompanhamento de manutenção para equipamento que o Home Assistant não alcança.",
        "maint_intro": (
            "Bombas de circulação, bombas de retorno, escumadores, reatores — "
            "tudo o que limpa à mão. Uma entrada por marca, um aparelho por "
            "equipamento, quatro entidades por tarefa: um botão que regista o "
            "trabalho, um número para o intervalo, um interruptor para silenciar "
            "os avisos e uma data para retroagir a última intervenção."
        ),
        "maint_features": "**Funções principais:**",
        "maint_f1": "Predefinições para Tunze, Jebao e equipamento genérico, com os intervalos do fabricante quando publicados",
        "maint_f2": "Uma biblioteca comum de 22 tarefas, traduzida em 8 idiomas",
        "maint_f3": "Retroatividade, para que um equipamento novo não comece em «nunca feito»",
        "maint_f4": "Serviço `reef_maintenance.reset` — cole uma etiqueta NFC na bomba e leia-a quando terminar",
        "maint_f5": "Mesmo contrato `reef_role` das integrações ligadas: as tarefas aparecem na vista de manutenção do cartão",
        "install": "**Instalação:**",
        "maint_install": "Pesquise \"reef-maintenance\" em *Definições > Marketplace*.",
        "tank_title": "Uma imagem viva do seu aquário no painel.",
        "tank_intro": "A integração por trás do cartão de aquário do ha-reef-card: a sua foto, a água iluminada pelas suas lâmpadas reais, peixes e corais animados, e os seus dispositivos e entidades. Guarda os aquários, as suas imagens e a sua fauna, e regista as alimentações.",
        "tank_f1": "Contorne a água, a areia e as rochas na sua própria foto — ou desenhe o aquário com texturas de rocha e areia",
        "tank_f2": "Peixes em cardume, em águas abertas, na areia ou a espreitar da toca, que se escondem atrás das rochas à noite",
        "tank_f3": "Água tingida pelas suas lâmpadas (ReefLED ou qualquer luz), corais a ondular com as bombas",
        "tank_f4": "Alimentações registadas a partir de alimentadores, atalhos ou um serviço; número de peixes e corais como sensores; pH e ORP vigiados face ao histórico do próprio aquário",
        "tank_f5": "Espécies do [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), atualizadas automaticamente",
        "tank_f6": "Aquário marinho, de água doce ou salobra: o editor só propõe as espécies que vivem na sua água",
        "tank_f7": "Testes de água (KH, Ca, Mg, NO3, PO4…) registados a partir do cartão ou por um serviço e guardados como sensores, um por parâmetro",
        "tank_f8": "O seu aquário mostrado em direto no seu lugar na vista 3D da sua casa, com [House View](https://github.com/Elwinmage/ha-house-view-component) ([vídeo](https://youtu.be/MyXz5AVbtJI))",
        "tank_install": "Pesquise \"ReefTank\" em *Definições > Marketplace*, e instale ha-reef-card para o cartão.",
        "contact_title": "💬 Contacto e suporte",
        "contact_q": "**Perguntas e pedidos de funcionalidades:** abra uma discussão no projeto em causa —",
        "contact_b": "**Relatórios de erros:** abra uma issue nesse mesmo projeto, com os detalhes.",
        "contact_s": "**Apoiar o projeto:**",
    },
}

# Card highlights, per device key and language. Short on purpose: the detail
# belongs in the card's own README, the site only says what it is worth.
CARD_HIGHLIGHTS = {
    "en": {
        "dose": "Full scheduling, manual dosing, priming and calibration, supplement management, usage tracking, dose regulation (assisted dosing, brine), dose history",
        "mat": "Animated roll status, manual/auto/scheduled advance, sensor status, weekly and monthly graphs",
        "run": "Pump speed control, schedule editor, overskimming management",
        "ato": "Water level, leak probe, pump diagnostics, consumption graph, leak buzzer",
        "control": "Probes with level bars, trends and 7-day history, guided pH/EC/ORP/temperature calibration, 12V ports, ATO, buzzer, paired power center",
        "power": "Per-socket control, on/off/schedule/probe modes, linked devices, local temperature probe or ReefControl link",
        "led": "Sky with sun and moon, beam with the day's program, intensity/colour or white/blue sliders, program editor (kelvin or white/blue, clouds), weather mode, groups with staggered sunrise, acclimation",
        "wave": "Animated pump view, speed and direction, wave library, schedule editor with time slots, pump groups",
        "drift": "Pump speed on the picture, faults, feed pause, time-slot program editor",
        "runner": "Return or skimmer pump view following the integration's role, speed, faults, time-slot program editor",
        "evo": "Same view as the ReefDose: supplement bottle and coloured tube per channel, level and days left, daily dose progress, manual run, dose table editor, calibration, upcoming dose queue",
        "chihiros": "Same view as the Reefdoser EVO, over Bluetooth through a chihiros integration and ha-reeftank-component: supplement, program editor, assisted dosing, maintenance tasks",
        "seneye": "Rings or gauges for temperature, pH, NH3, O2 and light, trends, water parameter bands, feeds the tests of the aquarium",
        "backup": "Power flows of the mains, the battery and the pumps, drawn with Power Flow Card Plus",
        "feeder": "Live picture of the feeder, feeding slots, reserve warning, feed now",
        "aquarium": "Your tank photo with live devices and entities, water tinted by your lamps, animated fish and corals, seven-tab scene editor",
        "vote": None,
    },
    "fr": {
        "dose": "Planification complète, dosage manuel, amorçage et calibration, gestion des suppléments, suivi de l'utilisation, régulation du dosage (assisté, saumure), historique des doses",
        "mat": "État du rouleau animé, avance manuelle/auto/programmée, état du capteur, graphiques hebdo et mensuels",
        "run": "Contrôle de la vitesse de pompe, éditeur de programmes, gestion du surécumage",
        "ato": "Niveau d'eau, sonde de fuite, diagnostic pompe, graphe de consommation, buzzer de fuite",
        "control": "Sondes avec barres de niveau, tendances et historique 7 jours, calibration guidée pH/EC/ORP/température, ports 12V, ATO, buzzer, multiprise appairée",
        "power": "Contrôle par prise, modes marche/arrêt/programme/sonde, appareils liés, sonde de température locale ou lien ReefControl",
        "led": "Ciel avec soleil et lune, faisceau avec le programme du jour, curseurs intensité/couleur ou blanc/bleu, éditeur de programmes (kelvin ou blanc/bleu, nuages), mode météo, groupes avec lever décalé, acclimatation",
        "wave": "Vue animée de la pompe, vitesse et direction, librairie de vagues, éditeur de programme par créneaux, groupes de pompes",
        "drift": "Vitesse de la pompe sur l'image, défauts, pause nourrissage, éditeur de programme par créneaux",
        "runner": "Vue pompe de remontée ou d'écumeur selon le rôle de l'intégration, vitesse, défauts, éditeur de programme par créneaux",
        "evo": "Même vue que la ReefDose : flacon de supplément et tuyau coloré par canal, niveau et jours restants, progression de la dose du jour, dosage manuel, éditeur du programme de doses, calibration, file des prochaines doses",
        "chihiros": "Même vue que la Reefdoser EVO, en Bluetooth via une intégration chihiros et ha-reeftank-component : supplément, éditeur de programme, dosage assisté, tâches d'entretien",
        "seneye": "Anneaux ou jauges pour la température, le pH, le NH3, l'O2 et la lumière, tendances, plages des paramètres d'eau, alimente les mesures de l'aquarium",
        "backup": "Flux d'énergie du secteur, de la batterie et des pompes, dessinés avec Power Flow Card Plus",
        "feeder": "Image vivante du distributeur, créneaux de nourrissage, alerte de réserve, nourrir maintenant",
        "aquarium": "La photo de votre bac avec appareils et entités en direct, l'eau teintée par vos lampes, poissons et coraux animés, éditeur de scène en sept onglets",
        "vote": None,
    },
    "de": {
        "dose": "Vollständige Planung, manuelle Dosierung, Entlüften und Kalibrieren, Zusatzstoffverwaltung, Verbrauchsverfolgung, Dosierregelung (assistiert, Salzlösung), Dosierverlauf",
        "mat": "Animierter Rollenstatus, manueller/automatischer/geplanter Vorschub, Sensorstatus, Wochen- und Monatsgrafiken",
        "run": "Pumpendrehzahl, Zeitplan-Editor, Überschäumen-Verwaltung",
        "ato": "Wasserstand, Lecksonde, Pumpendiagnose, Verbrauchsdiagramm, Leck-Summer",
        "control": "Sonden mit Pegelbalken, Trends und 7-Tage-Verlauf, geführte pH/EC/ORP/Temperatur-Kalibrierung, 12V-Ports, ATO, Summer, gekoppelte Steckdosenleiste",
        "power": "Steuerung pro Steckdose, Modi Ein/Aus/Zeitplan/Sonde, verknüpfte Geräte, lokale Temperatursonde oder ReefControl-Verbindung",
        "led": "Himmel mit Sonne und Mond, Lichtkegel mit dem Tagesprogramm, Regler für Intensität/Farbe oder Weiß/Blau, Programm-Editor (Kelvin oder Weiß/Blau, Wolken), Wettermodus, Gruppen mit versetztem Sonnenaufgang, Akklimatisierung",
        "wave": "Animierte Pumpenansicht, Geschwindigkeit und Richtung, Wellenbibliothek, Zeitplan-Editor mit Zeitfenstern, Pumpengruppen",
        "drift": "Pumpendrehzahl im Bild, Störungen, Fütterungspause, Zeitfenster-Programm-Editor",
        "runner": "Ansicht als Förder- oder Abschäumerpumpe je nach Rolle in der Integration, Drehzahl, Störungen, Zeitfenster-Programm-Editor",
        "evo": "Gleiche Ansicht wie die ReefDose: Supplement-Flasche und farbiger Schlauch pro Kanal, Füllstand und verbleibende Tage, Fortschritt der Tagesdosis, manuelles Dosieren, Editor des Dosierprogramms, Kalibrierung, Warteschlange der nächsten Dosen",
        "chihiros": "Gleiche Ansicht wie beim Reefdoser EVO, per Bluetooth über eine chihiros-Integration und ha-reeftank-component: Ergänzung, Programmeditor, assistierte Dosierung, Wartungsaufgaben",
        "seneye": "Ringe oder Anzeigen für Temperatur, pH, NH3, O2 und Licht, Tendenzen, Bereiche der Wasserwerte, speist die Messwerte des Aquariums",
        "backup": "Energieflüsse von Netz, Batterie und Pumpen, gezeichnet mit Power Flow Card Plus",
        "feeder": "Lebendiges Bild des Automaten, Fütterungsplätze, Vorratswarnung, Jetzt füttern",
        "aquarium": "Das Foto Ihres Beckens mit Live-Geräten und -Entitäten, vom Licht Ihrer Lampen getöntes Wasser, animierte Fische und Korallen, Szeneneditor mit sieben Reitern",
        "vote": None,
    },
    "es": {
        "dose": "Planificación completa, dosificación manual, cebado y calibración, gestión de suplementos, seguimiento de uso, regulación de dosificación (asistida, salmuera), historial de dosis",
        "mat": "Estado del rollo animado, avance manual/automático/programado, estado del sensor, gráficos semanales y mensuales",
        "run": "Control de velocidad de bomba, editor de programas, gestión del sobreespumado",
        "ato": "Nivel de agua, sonda de fugas, diagnóstico de bomba, gráfico de consumo, zumbador de fuga",
        "control": "Sondas con barras de nivel, tendencias e historial de 7 días, calibración guiada pH/EC/ORP/temperatura, puertos 12V, ATO, zumbador, regleta emparejada",
        "power": "Control por toma, modos encendido/apagado/programa/sonda, dispositivos vinculados, sonda de temperatura local o enlace ReefControl",
        "led": "Cielo con sol y luna, haz con el programa del día, deslizadores intensidad/color o blanco/azul, editor de programas (kelvin o blanco/azul, nubes), modo meteorológico, grupos con amanecer escalonado, aclimatación",
        "wave": "Vista animada de la bomba, velocidad y dirección, biblioteca de olas, editor de programa por franjas, grupos de bombas",
        "drift": "Velocidad de la bomba en la imagen, fallos, pausa de alimentación, editor de programa por franjas",
        "runner": "Vista de bomba de retorno o de skimmer según el rol de la integración, velocidad, fallos, editor de programa por franjas",
        "evo": "La misma vista que la ReefDose: botella de suplemento y tubo de color por canal, nivel y días restantes, progreso de la dosis diaria, dosificación manual, editor del programa de dosis, calibración, cola de próximas dosis",
        "chihiros": "La misma vista que la Reefdoser EVO, por Bluetooth mediante una integración chihiros y ha-reeftank-component: suplemento, editor de programa, dosificación asistida, tareas de mantenimiento",
        "seneye": "Anillos o indicadores de temperatura, pH, NH3, O2 y luz, tendencias, rangos de los parámetros del agua, alimenta las medidas del acuario",
        "backup": "Flujos de energía de la red, la batería y las bombas, dibujados con Power Flow Card Plus",
        "feeder": "Imagen viva del comedero, franjas de alimentación, aviso de reserva, alimentar ahora",
        "aquarium": "La foto de su acuario con dispositivos y entidades en vivo, agua teñida por sus lámparas, peces y corales animados, editor de escena de siete pestañas",
        "vote": None,
    },
    "it": {
        "dose": "Pianificazione completa, dosaggio manuale, adescamento e calibrazione, gestione dei supplementi, monitoraggio dei consumi, regolazione del dosaggio (assistito, salamoia), cronologia delle dosi",
        "mat": "Stato del rotolo animato, avanzamento manuale/automatico/programmato, stato del sensore, grafici settimanali e mensili",
        "run": "Controllo della velocità della pompa, editor dei programmi, gestione della sovraschiumazione",
        "ato": "Livello dell'acqua, sonda perdite, diagnostica pompa, grafico dei consumi, buzzer perdite",
        "control": "Sonde con barre di livello, tendenze e storico 7 giorni, calibrazione guidata pH/EC/ORP/temperatura, porte 12V, ATO, buzzer, multipresa associata",
        "power": "Controllo per presa, modalità acceso/spento/programma/sonda, dispositivi collegati, sonda di temperatura locale o collegamento ReefControl",
        "led": "Cielo con sole e luna, fascio con il programma del giorno, cursori intensità/colore o bianco/blu, editor dei programmi (kelvin o bianco/blu, nuvole), modalità meteo, gruppi con alba sfalsata, acclimatazione",
        "wave": "Vista animata della pompa, velocità e direzione, libreria delle onde, editor del programma a fasce orarie, gruppi di pompe",
        "drift": "Velocità della pompa sull'immagine, guasti, pausa alimentazione, editor del programma a fasce orarie",
        "runner": "Vista pompa di risalita o dello schiumatoio secondo il ruolo nell'integrazione, velocità, guasti, editor del programma a fasce orarie",
        "evo": "La stessa vista della ReefDose: flacone di integratore e tubo colorato per canale, livello e giorni rimanenti, avanzamento della dose giornaliera, dosaggio manuale, editor del programma di dosaggio, calibrazione, coda delle prossime dosi",
        "chihiros": "La stessa vista della Reefdoser EVO, via Bluetooth tramite un'integrazione chihiros e ha-reeftank-component: integratore, editor del programma, dosaggio assistito, attività di manutenzione",
        "seneye": "Anelli o indicatori per temperatura, pH, NH3, O2 e luce, tendenze, intervalli dei parametri dell'acqua, alimenta le misure dell'acquario",
        "backup": "Flussi di energia di rete, batteria e pompe, disegnati con Power Flow Card Plus",
        "feeder": "Immagine viva della mangiatoia, fasce di alimentazione, avviso riserva, alimenta ora",
        "aquarium": "La foto della tua vasca con dispositivi ed entità in tempo reale, acqua tinta dalle tue lampade, pesci e coralli animati, editor di scena a sette schede",
        "vote": None,
    },
    "pl": {
        "dose": "Pełne harmonogramowanie, dozowanie ręczne, zalewanie i kalibracja, zarządzanie suplementami, śledzenie zużycia, regulacja dozowania (wspomagana, solanka), historia dawek",
        "mat": "Animowany stan rolki, przesuw ręczny/automatyczny/zaplanowany, stan czujnika, wykresy tygodniowe i miesięczne",
        "run": "Sterowanie prędkością pompy, edytor harmonogramów, zarządzanie nadmiernym odpienianiem",
        "ato": "Poziom wody, sonda wycieku, diagnostyka pompy, wykres zużycia, buzzer wycieku",
        "control": "Sondy z paskami poziomu, trendami i historią 7 dni, prowadzona kalibracja pH/EC/ORP/temperatury, porty 12V, ATO, buzzer, sparowana listwa zasilająca",
        "power": "Sterowanie per gniazdo, tryby wł./wył./harmonogram/sonda, powiązane urządzenia, lokalna sonda temperatury lub połączenie z ReefControl",
        "led": "Niebo ze słońcem i księżycem, wiązka z programem dnia, suwaki intensywność/kolor lub biały/niebieski, edytor programów (kelwiny lub biały/niebieski, chmury), tryb pogodowy, grupy z przesuniętym wschodem, aklimatyzacja",
        "wave": "Animowany widok pompy, prędkość i kierunek, biblioteka fal, edytor harmonogramu w przedziałach czasu, grupy pomp",
        "drift": "Prędkość pompy na obrazie, usterki, pauza karmienia, edytor programu w przedziałach czasu",
        "runner": "Widok pompy powrotnej lub odpieniacza zgodnie z rolą w integracji, prędkość, usterki, edytor programu w przedziałach czasu",
        "evo": "Ten sam widok co ReefDose: butelka suplementu i kolorowy wężyk na kanał, poziom i pozostałe dni, postęp dawki dziennej, dozowanie ręczne, edytor programu dawek, kalibracja, kolejka następnych dawek",
        "chihiros": "Ten sam widok co Reefdoser EVO, przez Bluetooth za pośrednictwem integracji chihiros i ha-reeftank-component: suplement, edytor programu, dozowanie wspomagane, zadania konserwacyjne",
        "seneye": "Pierścienie lub wskaźniki temperatury, pH, NH3, O2 i światła, trendy, zakresy parametrów wody, zasila pomiary akwarium",
        "backup": "Przepływy energii sieci, baterii i pomp, rysowane przez Power Flow Card Plus",
        "feeder": "Żywy obraz karmnika, sloty karmienia, ostrzeżenie o zapasie, nakarm teraz",
        "aquarium": "Zdjęcie akwarium z urządzeniami i encjami na żywo, woda zabarwiona przez Twoje lampy, animowane ryby i koralowce, edytor sceny z siedmioma zakładkami",
        "vote": None,
    },
    "pt": {
        "dose": "Planeamento completo, doseamento manual, escorvamento e calibração, gestão de suplementos, acompanhamento do consumo, regulação da dosagem (assistida, salmoura), histórico das doses",
        "mat": "Estado do rolo animado, avanço manual/automático/programado, estado do sensor, gráficos semanais e mensais",
        "run": "Controlo da velocidade da bomba, editor de programas, gestão da sobre-escumação",
        "ato": "Nível de água, sonda de fugas, diagnóstico da bomba, gráfico de consumo, buzzer de fuga",
        "control": "Sondas com barras de nível, tendências e histórico de 7 dias, calibração guiada pH/EC/ORP/temperatura, portas 12V, ATO, buzzer, régua emparelhada",
        "power": "Controlo por tomada, modos ligado/desligado/programa/sonda, aparelhos associados, sonda de temperatura local ou ligação ReefControl",
        "led": "Céu com sol e lua, feixe com o programa do dia, cursores intensidade/cor ou branco/azul, editor de programas (kelvin ou branco/azul, nuvens), modo meteorológico, grupos com nascer escalonado, aclimatação",
        "wave": "Vista animada da bomba, velocidade e direção, biblioteca de ondas, editor de programa por faixas horárias, grupos de bombas",
        "drift": "Velocidade da bomba na imagem, falhas, pausa de alimentação, editor de programa por faixas horárias",
        "runner": "Vista de bomba de retorno ou de escumador segundo o papel na integração, velocidade, falhas, editor de programa por faixas horárias",
        "evo": "A mesma vista da ReefDose: frasco de suplemento e tubo colorido por canal, nível e dias restantes, progresso da dose diária, doseamento manual, editor do programa de doses, calibração, fila das próximas doses",
        "chihiros": "A mesma vista do Reefdoser EVO, por Bluetooth através de uma integração chihiros e do ha-reeftank-component: suplemento, editor de programa, dosagem assistida, tarefas de manutenção",
        "seneye": "Anéis ou indicadores de temperatura, pH, NH3, O2 e luz, tendências, faixas dos parâmetros da água, alimenta as medições do aquário",
        "backup": "Fluxos de energia da rede, da bateria e das bombas, desenhados com Power Flow Card Plus",
        "feeder": "Imagem viva do alimentador, períodos de alimentação, aviso de reserva, alimentar agora",
        "aquarium": "A foto do seu aquário com dispositivos e entidades em direto, água tingida pelas suas lâmpadas, peixes e corais animados, editor de cena com sete separadores",
        "vote": None,
    },
}

# Demo videos for the card section. Each entry is (youtube_id, label_key).
# Set youtube_id to None for a placeholder (not yet published).
# To add a new video: append one line here and one label per language below.
CARD_VIDEOS = [
    ("Qee5LH0T9wQ", "demo_dose"),
    ("yyNyUSitb1E", "demo_mat"),
    ("Xxv38OPqiGI", "demo_run"),
    ("Ko46fHonOP4", "demo_maint"),
    ("2R0DHp2eqT4", "demo_ato"),
    # Shared by ReefControl and ReefControl-Power: set the id once published
    ("voFobfc7Slk", "demo_control"),
    ("pA49z8QjTN4", "demo_led"),
    ("sYVeE0zV3eo", "demo_wave"),
    ("9Gh4YE6Ck9g", "demo_aquamedic"),
    ("NVk8CmkF0Xc", "demo_evo"),
    ("ZtYobmQZf9k", "demo_aquarium"),
    # House View (ha-house-view-component), where an aquarium shows on its tank
    ("MyXz5AVbtJI", "demo_house"),
]

# Card documentation pages showing each video, by page slug: the video link
# at the top of doc/en/<slug>.md and doc/<lang>/<slug>.<lang>.md in
# ha-reef-card is rewritten with the id above, so publishing a video is one
# edit here. A None id leaves the pages alone (their VIDEO_ID placeholder).
# A page showing several videos names which one, counted from 0 in page
# order, as (slug, index); a bare slug is its first video.
CARD_VIDEO_PAGES = {
    "demo_dose": ["reefdose"],
    "demo_mat": ["reefmat"],
    "demo_run": ["reefrun"],
    "demo_maint": ["maintenance"],
    "demo_ato": ["reefato"],
    "demo_control": ["reefcontrol", "reefcontrol-power"],
    "demo_led": ["reefled"],
    "demo_wave": ["reefwave"],
    "demo_aquamedic": ["aquamedic"],
    "demo_evo": [("aquamedic", 1)],
    "demo_aquarium": ["aquarium"],
}

# README demo galleries: the videos each repository shows, between the
# demo-videos markers of README.md and doc/<lang>/README.<lang>.md (put
# right before the Related projects block on a first run). Each integration
# shows the videos of its devices, the card all of them.
README_VIDEOS = {
    "ha-reef-card": [key for _, key in CARD_VIDEOS],
    "ha-reefbeat-component": [
        "demo_dose",
        "demo_mat",
        "demo_run",
        "demo_ato",
        "demo_control",
        "demo_led",
        "demo_wave",
    ],
    "ha-aquamedic-component": ["demo_aquamedic", "demo_evo"],
}

# Title of the README gallery, per language.
README_VIDEO_TITLE = {
    "en": "Demo videos",
    "fr": "Vidéos de démonstration",
    "de": "Demo-Videos",
    "es": "Vídeos de demostración",
    "it": "Video dimostrativi",
    "nl": "Demovideo's",
    "pl": "Filmy demonstracyjne",
    "pt": "Vídeos de demonstração",
}

# A YouTube thumbnail linking to its video, whatever id (or placeholder) it
# currently carries: both ids are replaced together.
_VIDEO_LINK = re.compile(
    r"(https://img\.youtube\.com/vi/)[A-Za-z0-9_-]+(/0\.jpg\)\]\(https://www\.youtube\.com/watch\?v=)[A-Za-z0-9_-]+"
)

VIDEO_LABELS = {
    "en": {
        "demo_dose": "ReefDose demo",
        "demo_mat": "ReefMat demo",
        "demo_run": "ReefRun demo",
        "demo_maint": "Maintenance demo",
        "demo_ato": "ReefATO+ demo",
        "demo_control": "ReefControl & ReefControl-Power demo",
        "demo_led": "ReefLed demo",
        "demo_wave": "ReefWave demo",
        "demo_aquamedic": "Aqua Medic demo",
        "demo_evo": "Reefdoser EVO demo",
        "demo_aquarium": "Aquarium view demo",
        "demo_house": "House View demo (3D view of the house)",
    },
    "fr": {
        "demo_dose": "Démo ReefDose",
        "demo_mat": "Démo ReefMat",
        "demo_run": "Démo ReefRun",
        "demo_maint": "Démo Maintenance",
        "demo_ato": "Démo ReefATO+",
        "demo_control": "Démo ReefControl & ReefControl-Power",
        "demo_led": "Démo ReefLed",
        "demo_wave": "Démo ReefWave",
        "demo_aquamedic": "Démo Aqua Medic",
        "demo_evo": "Démo Reefdoser EVO",
        "demo_aquarium": "Démo vue aquarium",
        "demo_house": "Démo House View (vue 3D de la maison)",
    },
    "de": {
        "demo_dose": "ReefDose-Demo",
        "demo_mat": "ReefMat-Demo",
        "demo_run": "ReefRun-Demo",
        "demo_maint": "Wartungs-Demo",
        "demo_ato": "ReefATO+-Demo",
        "demo_control": "ReefControl- & ReefControl-Power-Demo",
        "demo_led": "ReefLed-Demo",
        "demo_wave": "ReefWave-Demo",
        "demo_aquamedic": "Aqua-Medic-Demo",
        "demo_evo": "Reefdoser-EVO-Demo",
        "demo_aquarium": "Aquarienansicht-Demo",
        "demo_house": "House-View-Demo (3D-Ansicht des Hauses)",
    },
    "es": {
        "demo_dose": "Demo ReefDose",
        "demo_mat": "Demo ReefMat",
        "demo_run": "Demo ReefRun",
        "demo_maint": "Demo Mantenimiento",
        "demo_ato": "Demo ReefATO+",
        "demo_control": "Demo ReefControl & ReefControl-Power",
        "demo_led": "Demo ReefLed",
        "demo_wave": "Demo ReefWave",
        "demo_aquamedic": "Demo Aqua Medic",
        "demo_evo": "Demo Reefdoser EVO",
        "demo_aquarium": "Demo vista de acuario",
        "demo_house": "Demo House View (vista 3D de la casa)",
    },
    "it": {
        "demo_dose": "Demo ReefDose",
        "demo_mat": "Demo ReefMat",
        "demo_run": "Demo ReefRun",
        "demo_maint": "Demo Manutenzione",
        "demo_ato": "Demo ReefATO+",
        "demo_control": "Demo ReefControl & ReefControl-Power",
        "demo_led": "Demo ReefLed",
        "demo_wave": "Demo ReefWave",
        "demo_aquamedic": "Demo Aqua Medic",
        "demo_evo": "Demo Reefdoser EVO",
        "demo_aquarium": "Demo vista acquario",
        "demo_house": "Demo House View (vista 3D della casa)",
    },
    "nl": {
        "demo_dose": "ReefDose-demo",
        "demo_mat": "ReefMat-demo",
        "demo_run": "ReefRun-demo",
        "demo_maint": "Onderhoudsdemo",
        "demo_ato": "ReefATO+-demo",
        "demo_control": "ReefControl- & ReefControl-Power-demo",
        "demo_led": "ReefLed-demo",
        "demo_wave": "ReefWave-demo",
        "demo_aquamedic": "Aqua Medic-demo",
        "demo_evo": "Reefdoser EVO-demo",
        "demo_aquarium": "Demo van de aquariumweergave",
        "demo_house": "House View-demo (3D-weergave van het huis)",
    },
    "pl": {
        "demo_dose": "Demo ReefDose",
        "demo_mat": "Demo ReefMat",
        "demo_run": "Demo ReefRun",
        "demo_maint": "Demo Konserwacja",
        "demo_ato": "Demo ReefATO+",
        "demo_control": "Demo ReefControl & ReefControl-Power",
        "demo_led": "Demo ReefLed",
        "demo_wave": "Demo ReefWave",
        "demo_aquamedic": "Demo Aqua Medic",
        "demo_evo": "Demo Reefdoser EVO",
        "demo_aquarium": "Demo widoku akwarium",
        "demo_house": "Demo House View (widok 3D domu)",
    },
    "pt": {
        "demo_dose": "Demo ReefDose",
        "demo_mat": "Demo ReefMat",
        "demo_run": "Demo ReefRun",
        "demo_maint": "Demo Manutenção",
        "demo_ato": "Demo ReefATO+",
        "demo_control": "Demo ReefControl & ReefControl-Power",
        "demo_led": "Demo ReefLed",
        "demo_wave": "Demo ReefWave",
        "demo_aquamedic": "Demo Aqua Medic",
        "demo_evo": "Demo Reefdoser EVO",
        "demo_aquarium": "Demo vista de aquário",
        "demo_house": "Demo House View (vista 3D da casa)",
    },
}

COLORIMETER = {
    'en': (
        'Reads your water tests in place of the eye.',
        'A 3D-printed chamber and an ESP32-S3 camera board: the vial is read under always the same light against the colour chart of its kit, photographed once. Reaction timers, recognition of the test from its colour, on its own (screen and buttons), from its own page or from Home Assistant. Each value is recorded in ha-reeftank-component and comes back with its trend and the dose a ReefDose (redsea), a Reefdoser EVO (aquamedic) or a Chihiros pump (reeftank) in assisted dosing proposes from it: yes sets it on the pump, no leaves it pending.',
        '**Installation:** printed parts, then a ready-made image flashed from the browser (ESPHome); the guide, in eight languages, is in the repository.',
    ),
    'fr': (
        "Lit vos tests d'eau à la place de l'œil.",
        "Une chambre imprimée en 3D et une carte ESP32-S3 avec caméra : la fiole est lue sous une lumière toujours identique, face à l'échelle de couleurs de son kit, photographiée une fois. Minuteries de réaction, reconnaissance du test à sa couleur, seul (écran et boutons), depuis sa propre page ou depuis Home Assistant. Chaque valeur est enregistrée dans ha-reeftank-component et revient avec sa tendance et la dose qu'une ReefDose (redsea), une Reefdoser EVO (aquamedic) ou une pompe Chihiros (reeftank) en dosage assisté en déduit : oui la règle sur la pompe, non la laisse en attente.",
        '**Installation :** pièces imprimées, puis une image toute prête flashée depuis le navigateur (ESPHome) ; le guide, en huit langues, est dans le dépôt.',
    ),
    'de': (
        'Liest Ihre Wassertests anstelle des Auges.',
        'Eine 3D-gedruckte Kammer und ein ESP32-S3-Board mit Kamera: Die Küvette wird unter immer demselben Licht gegen die Farbskala ihres Tests gelesen, die einmal fotografiert wurde. Reaktions-Timer, Erkennung des Tests an seiner Farbe, allein (Display und Tasten), über die eigene Seite oder aus Home Assistant. Jeder Wert wird in ha-reeftank-component gespeichert und kommt mit seiner Tendenz und der Dosis zurück, die eine ReefDose (redsea), ein Reefdoser EVO (aquamedic) oder eine Chihiros-Pumpe (reeftank) in assistierter Dosierung daraus vorschlägt: Ja stellt sie an der Pumpe ein, Nein lässt sie ausstehen.',
        '**Installation:** Druckteile, dann ein fertiges Image, im Browser geflasht (ESPHome); die Anleitung in acht Sprachen liegt im Repository.',
    ),
    'es': (
        'Lee sus tests de agua en lugar del ojo.',
        'Una cámara impresa en 3D y una placa ESP32-S3 con cámara: el vial se lee bajo una luz siempre igual frente a la escala de colores de su kit, fotografiada una sola vez. Temporizadores de reacción, reconocimiento del test por su color, solo (pantalla y botones), desde su propia página o desde Home Assistant. Cada valor se registra en ha-reeftank-component y vuelve con su tendencia y la dosis que una ReefDose (redsea), una Reefdoser EVO (aquamedic) o una bomba Chihiros (reeftank) en dosificación asistida propone a partir de él: sí la ajusta en la bomba, no la deja pendiente.',
        '**Instalación:** piezas impresas, y luego una imagen lista grabada desde el navegador (ESPHome); la guía, en ocho idiomas, está en el repositorio.',
    ),
    'it': (
        "Legge i vostri test dell'acqua al posto dell'occhio.",
        'Una camera stampata in 3D e una scheda ESP32-S3 con fotocamera: la provetta viene letta sotto una luce sempre uguale di fronte alla scala dei colori del suo kit, fotografata una volta. Timer di reazione, riconoscimento del test dal colore, da solo (schermo e pulsanti), dalla sua pagina o da Home Assistant. Ogni valore viene registrato in ha-reeftank-component e torna con la sua tendenza e la dose che una ReefDose (redsea), una Reefdoser EVO (aquamedic) o una pompa Chihiros (reeftank) in dosaggio assistito ne ricava: sì la imposta sulla pompa, no la lascia in sospeso.',
        "**Installazione:** pezzi stampati, poi un'immagine pronta programmata dal browser (ESPHome); la guida, in otto lingue, è nel repository.",
    ),
    'pl': (
        'Odczytuje testy wody zamiast oka.',
        'Komora wydrukowana w 3D i płytka ESP32-S3 z kamerą: fiolka jest odczytywana w zawsze tym samym świetle względem skali barw swojego zestawu, sfotografowanej raz. Liczniki czasu reakcji, rozpoznawanie testu po kolorze, samodzielnie (ekran i przyciski), z własnej strony albo z Home Assistant. Każda wartość jest zapisywana w ha-reeftank-component i wraca z trendem oraz dawką, którą proponuje z niej ReefDose (redsea), Reefdoser EVO (aquamedic) lub pompa Chihiros (reeftank) w dozowaniu wspomaganym: tak ustawia ją na pompie, nie zostawia ją do decyzji.',
        '**Instalacja:** części drukowane, potem gotowy obraz wgrany z przeglądarki (ESPHome); instrukcja w ośmiu językach jest w repozytorium.',
    ),
    'pt': (
        'Lê os seus testes de água no lugar do olho.',
        'Uma câmara impressa em 3D e uma placa ESP32-S3 com câmara: o frasco é lido sob uma luz sempre igual em frente à escala de cores do seu kit, fotografada uma vez. Temporizadores de reação, reconhecimento do teste pela cor, sozinho (ecrã e botões), a partir da sua própria página ou do Home Assistant. Cada valor é registado no ha-reeftank-component e volta com a sua tendência e a dose que uma ReefDose (redsea), um Reefdoser EVO (aquamedic) ou uma bomba Chihiros (reeftank) em doseamento assistido propõe a partir dele: sim define-a na bomba, não deixa-a pendente.',
        '**Instalação:** peças impressas, depois uma imagem pronta gravada a partir do navegador (ESPHome); o guia, em oito idiomas, está no repositório.',
    ),
}


# reef-co2-scrubber: title, body, installation.
SCRUBBER = {
    "en": (
        "Raises the pH of the tank by taking the CO₂ out of the skimmer's air.",
        "A 3D-printed recirculating CO₂ scrubber (soda lime): the air of the skimmer cup goes back through the soda lime instead of being released in the room. With its water trap and its monitoring in Home Assistant: soda lime usage seen by a camera, air flow and trap level, its own Lovelace card and a blueprint for the three alerts.",
        "**Installation:** printed parts (STL and STEP), then the firmware (MQTT or ESPHome); the guide is in English and French.",
    ),
    "fr": (
        "Remonte le pH du bac en retirant le CO₂ de l'air de l'écumeur.",
        "Un épurateur de CO₂ à recirculation (chaux sodée) imprimé en 3D : l'air du godet de l'écumeur repasse par la chaux sodée au lieu d'être rejeté dans la pièce. Avec son piège à eau et son suivi dans Home Assistant : usure de la chaux sodée vue par une caméra, débit d'air et niveau du piège, sa propre carte Lovelace et un blueprint pour les trois alertes.",
        "**Installation :** pièces imprimées (STL et STEP), puis le firmware (MQTT ou ESPHome) ; le guide est en français et en anglais.",
    ),
    "de": (
        "Hebt den pH-Wert des Beckens, indem es der Luft des Abschäumers CO₂ entzieht.",
        "Ein 3D-gedruckter CO₂-Abscheider im Umluftbetrieb (Atemkalk): Die Luft aus dem Abschäumertopf läuft wieder durch den Atemkalk, statt in den Raum zu entweichen. Mit Wasserabscheider und Überwachung in Home Assistant: Verbrauch des Atemkalks per Kamera, Luftstrom und Füllstand des Abscheiders, eigene Lovelace-Karte und ein Blueprint für die drei Warnungen.",
        "**Installation:** Druckteile (STL und STEP), dann die Firmware (MQTT oder ESPHome); die Anleitung gibt es auf Englisch und Französisch.",
    ),
    "es": (
        "Sube el pH del acuario retirando el CO₂ del aire del skimmer.",
        "Un depurador de CO₂ con recirculación (cal sodada) impreso en 3D: el aire del vaso del skimmer vuelve a pasar por la cal sodada en lugar de salir a la habitación. Con su trampa de agua y su seguimiento en Home Assistant: desgaste de la cal sodada visto por una cámara, caudal de aire y nivel de la trampa, su propia tarjeta Lovelace y un blueprint para las tres alertas.",
        "**Instalación:** piezas impresas (STL y STEP) y después el firmware (MQTT o ESPHome); la guía está en inglés y en francés.",
    ),
    "it": (
        "Alza il pH della vasca togliendo la CO₂ dall'aria dello schiumatoio.",
        "Uno scrubber di CO₂ a ricircolo (calce sodata) stampato in 3D: l'aria del bicchiere dello schiumatoio ripassa nella calce sodata invece di uscire nella stanza. Con la sua trappola per l'acqua e il monitoraggio in Home Assistant: consumo della calce sodata visto da una fotocamera, flusso d'aria e livello della trappola, la sua scheda Lovelace e un blueprint per i tre avvisi.",
        "**Installazione:** pezzi stampati (STL e STEP), poi il firmware (MQTT o ESPHome); la guida è in inglese e in francese.",
    ),
    "pl": (
        "Podnosi pH akwarium, usuwając CO₂ z powietrza odpieniacza.",
        "Wydrukowany w 3D pochłaniacz CO₂ z recyrkulacją (wapno sodowane): powietrze z kubka odpieniacza wraca przez wapno sodowane, zamiast trafiać do pokoju. Z łapaczem wody i nadzorem w Home Assistant: zużycie wapna sodowanego widziane przez kamerę, przepływ powietrza i poziom łapacza, własna karta Lovelace i blueprint trzech alertów.",
        "**Instalacja:** części drukowane (STL i STEP), potem firmware (MQTT lub ESPHome); instrukcja jest po angielsku i francusku.",
    ),
    "pt": (
        "Sobe o pH do aquário retirando o CO₂ do ar do escumador.",
        "Um depurador de CO₂ com recirculação (cal sodada) impresso em 3D: o ar do copo do escumador volta a passar pela cal sodada em vez de sair para a divisão. Com o seu coletor de água e o seu acompanhamento no Home Assistant: consumo da cal sodada visto por uma câmara, fluxo de ar e nível do coletor, o seu próprio cartão Lovelace e um blueprint para os três alertas.",
        "**Instalação:** peças impressas (STL e STEP) e depois o firmware (MQTT ou ESPHome); o guia está em inglês e francês.",
    ),
}

# Status line of the projects not in service yet, with the 🚧 of the legend.
IN_DEVELOPMENT = {
    "en": "In development",
    "fr": "En cours de développement",
    "de": "In Entwicklung",
    "es": "En desarrollo",
    "it": "In fase di sviluppo",
    "pl": "W trakcie tworzenia",
    "pt": "Em desenvolvimento",
}


BLUEPRINTS = {
    "en": (
        "Automation blueprints for the whole ecosystem.",
        "Alerts you on your phone about overdue maintenance, found through the shared `reef_role` attribute so every integration is covered, and about devices that went unreachable. Tests your heaters one at a time, and warns you when a relay reads off while its appliance still draws power. Eight languages, one import button each.",
        "**Installation:** import from the repository, one button per language.",
    ),
    "fr": (
        "Blueprints d'automatisation pour tout l'écosystème.",
        "Vous prévient sur votre téléphone des entretiens en retard, trouvés via l'attribut commun `reef_role` pour couvrir toutes les intégrations, et des appareils devenus injoignables. Teste vos chauffages un par un, et vous avertit quand un relais est coupé alors que son appareil consomme encore. Huit langues, un bouton d'import par langue.",
        "**Installation :** import depuis le dépôt, un bouton par langue.",
    ),
    "de": (
        "Automatisierungs-Blueprints für das gesamte Ökosystem.",
        "Benachrichtigt Sie auf dem Telefon über überfällige Wartungen, gefunden über das gemeinsame Attribut `reef_role`, sodass jede Integration abgedeckt ist, und über nicht mehr erreichbare Geräte. Testet Ihre Heizer einzeln und warnt Sie, wenn ein Relais aus ist, sein Gerät aber noch Strom zieht. Acht Sprachen, je eine Import-Schaltfläche.",
        "**Installation:** Import aus dem Repository, eine Schaltfläche je Sprache.",
    ),
    "es": (
        "Blueprints de automatización para todo el ecosistema.",
        "Le avisa en el móvil de los mantenimientos vencidos, encontrados por el atributo común `reef_role` para cubrir todas las integraciones, y de los dispositivos que dejaron de responder. Prueba sus calentadores uno a uno y le avisa cuando un relé está apagado pero su aparato sigue consumiendo. Ocho idiomas, un botón de importación por idioma.",
        "**Instalación:** importe desde el repositorio, un botón por idioma.",
    ),
    "it": (
        "Blueprint di automazione per tutto l'ecosistema.",
        "Vi avvisa sul telefono delle manutenzioni scadute, trovate tramite l'attributo comune `reef_role` per coprire tutte le integrazioni, e dei dispositivi diventati irraggiungibili. Prova i riscaldatori uno alla volta e vi avvisa quando un relè è spento ma il suo apparecchio consuma ancora. Otto lingue, un pulsante di importazione per lingua.",
        "**Installazione:** importate dal repository, un pulsante per lingua.",
    ),
    "pl": (
        "Blueprinty automatyzacji dla całego ekosystemu.",
        "Powiadamia na telefonie o zaległych konserwacjach, znajdowanych przez wspólny atrybut `reef_role`, dzięki czemu obejmuje wszystkie integracje, oraz o urządzeniach, które przestały odpowiadać. Testuje grzałki pojedynczo i ostrzega, gdy przekaźnik jest wyłączony, a urządzenie nadal pobiera prąd. Osiem języków, jeden przycisk importu na język.",
        "**Instalacja:** import z repozytorium, jeden przycisk na język.",
    ),
    "pt": (
        "Blueprints de automação para todo o ecossistema.",
        "Avisa-o no telemóvel das manutenções em atraso, encontradas pelo atributo comum `reef_role` para que todas as integrações fiquem cobertas, e dos aparelhos que ficaram inacessíveis. Testa os seus aquecedores um a um e avisa-o quando um relé está desligado mas o aparelho continua a consumir. Oito idiomas, um botão de importação cada.",
        "**Instalação:** importe do repositório, um botão por idioma.",
    ),
}

# 3D models filed after the impeller tool. The tool entry and its viewer are
# hand-written; the entries of MODELS are generated.
RISERS = {
    "en": (
        "RedSea DC Skimmer foots",
        "Risers for the feet of the Red Sea DC skimmer, to set its height in "
        "the sump. Four versions: 80, 70, 60 and 50 mm.",
    ),
    "fr": (
        "Rehausseurs de pieds pour écumeur DC Red Sea",
        "Rehausseurs pour les pieds de l'écumeur DC Red Sea, pour régler sa "
        "hauteur dans la décante. Quatre versions : 80, 70, 60 et 50 mm.",
    ),
    "de": (
        "Fußerhöhungen für den Red Sea DC Skimmer",
        "Erhöhungen für die Füße des Red Sea DC Abschäumers, um seine Höhe im "
        "Technikbecken einzustellen. Vier Versionen: 80, 70, 60 und 50 mm.",
    ),
    "es": (
        "Elevadores de patas para skimmer DC Red Sea",
        "Elevadores para las patas del skimmer DC Red Sea, para ajustar su "
        "altura en el sump. Cuatro versiones: 80, 70, 60 y 50 mm.",
    ),
    "it": (
        "Rialzi per i piedini dello skimmer DC Red Sea",
        "Rialzi per i piedini dello schiumatoio DC Red Sea, per regolarne "
        "l'altezza nella sump. Quattro versioni: 80, 70, 60 e 50 mm.",
    ),
    "pl": (
        "Podwyższenia nóżek odpieniacza DC Red Sea",
        "Podwyższenia nóżek odpieniacza DC Red Sea, do ustawienia jego "
        "wysokości w sumpie. Cztery wersje: 80, 70, 60 i 50 mm.",
    ),
    "pt": (
        "Elevadores dos pés do skimmer DC Red Sea",
        "Elevadores para os pés do escumador DC Red Sea, para ajustar a sua "
        "altura na sump. Quatro versões: 80, 70, 60 e 50 mm.",
    ),
}

ORGANIZER = {
    "en": (
        "Organizer for Red Sea reef aquarium tests",
        "A storage system for the Red Sea reef water test kits.",
    ),
    "fr": (
        "Rangement pour tests d'aquarium récifal Red Sea",
        "Un système de rangement pour les kits de test d'eau récifale Red Sea.",
    ),
    "de": (
        "Organizer für Red Sea Riffaquarium-Tests",
        "Ein Aufbewahrungssystem für die Red Sea Wassertests fürs Riffaquarium.",
    ),
    "es": (
        "Organizador para tests de acuario de arrecife Red Sea",
        "Un sistema de almacenamiento para los kits de test de agua de arrecife "
        "Red Sea.",
    ),
    "it": (
        "Organizer per test di acquario marino Red Sea",
        "Un sistema di contenimento per i kit di test dell'acqua marina Red Sea.",
    ),
    "pl": (
        "Organizer na testy Red Sea do akwarium rafowego",
        "System przechowywania zestawów testów wody rafowej Red Sea.",
    ),
    "pt": (
        "Organizador para testes de aquário de recife Red Sea",
        "Um sistema de arrumação para os kits de teste de água de recife Red Sea.",
    ),
}

WATER_TESTS = {
    "en": "Water tests",
    "fr": "Tests de l'eau",
    "de": "Wassertests",
    "es": "Tests del agua",
    "it": "Test dell'acqua",
    "pl": "Testy wody",
    "pt": "Testes da água",
}

# One entry per model: its page, its texts per language as (title, body), and
# its viewer. A language without texts skips the entry, so a new model only
# needs them to appear. The viewer is drawn once `glb` is in reeftank/assets.
# `heading` opens a new group of models, per language.
MODELS = [
    {
        "url": "https://www.thingiverse.com/thing:7420525",
        "texts": RISERS,
        "glb": "assets/models/redsea-skimmer-risers.glb",
    },
    {
        "url": "https://www.thingiverse.com/thing:7429899",
        "texts": ORGANIZER,
        "glb": "assets/models/redsea-tests-organizer.glb",
        "heading": WATER_TESTS,
    },
]

START = "<!-- generated:{name}:start -->"
END = "<!-- generated:{name}:end -->"


def block(name: str, body: str) -> str:
    """Wrap generated content in its markers.

    Blank lines around the HTML comments are mandatory: kramdown requires
    tables (and other block elements) to start and end on block boundaries.
    Without them the pipe-table is not recognised and renders as inline text.
    """
    return f"{START.format(name=name)}\n\n{body}\n\n{END.format(name=name)}"


def beat_table(lang: str) -> str:
    t = T[lang]
    lines = [
        t["supported_devices"],
        "",
        f"> {t['legend']}",
        "",
        f"| {t['device']} | {t['models']} | {t['status']} |",
        "|------|------|------|",
    ]
    for name, models, status in BEAT_DEVICES:
        lines.append(f"| **{name}** | {models} | {t[status]} |")
    return "\n".join(lines)


def aqua_table(lang: str) -> str:
    t = T[lang]
    url = DISCUSS.format(repo="ha-aquamedic-component")
    lines = [
        t["supported_devices"],
        "",
        f"> {t['legend']}",
        "",
        f"| {t['device']} | {t['status']} |",
        "|------|------|",
    ]
    for name, kind, status in AQUA_DEVICES:
        cell = t[status]
        if status == NO:
            cell = f"{t[status]} — [{t['ask']}]({url})"
        lines.append(f"| **{name}** ({t[kind]}) | {cell} |")
    return "\n".join(lines)


def vson_table(lang: str) -> str:
    t = T[lang]
    lines = [
        t["supported_devices"],
        "",
        f"> {t['legend']}",
        "",
        f"| {t['device']} | {t['models']} | {t['status']} |",
        "|------|------|------|",
    ]
    for name, models, status in VSON_DEVICES:
        lines.append(f"| **{name}** | {models} | {t[status]} |")
    return "\n".join(lines)


def vson_section(lang: str) -> str:
    """VSON cloud feeders, filed among the integrations.

    The same WP8621 can run fully local on ESPHome; that hacked feeder is
    shown in the card section, and the ESPHome procedure is linked here.
    """
    repo = "https://github.com/Elwinmage/ha-vson-component"
    body = f"""#### 🐟 [ha-vson-component]({repo})

{VSON_INTRO[lang]}

{vson_table(lang)}"""
    return block("vson", body)


def card_table(lang: str) -> str:
    t = T[lang]
    hi = CARD_HIGHLIGHTS[lang]
    lines = [
        t["supported_devices"],
        "",
        f"> {t['legend']}",
        "",
        f"| {t['device']} | {t['status']} | {t['highlights']} |",
        "|------|------|------|",
    ]
    for name, status, key in CARD_DEVICES:
        # A device whose highlight is not translated yet waits for it
        if key not in hi:
            continue
        note = hi.get(key) or t["vote"]
        lines.append(f"| **{name}** | {t[status]} | {note} |")
    return "\n".join(lines)


def card_videos(lang: str, keys: list[str] | None = None) -> str:
    """Build the demo-video gallery for the card section.

    Videos are rendered as an HTML table with two columns, wrapping to new
    rows automatically.  Only entries with a non-None youtube_id are shown,
    so uncommenting a line in CARD_VIDEOS is all it takes to publish a new
    video on every language page.
    @param keys: the videos to show (all of them by default)
    """
    labels = VIDEO_LABELS[lang]
    active = [
        (vid, labels[key])
        for vid, key in CARD_VIDEOS
        if vid is not None and (keys is None or key in keys)
    ]
    if not active:
        return ""

    cols = 2
    cells = []
    for vid, label in active:
        thumb = f"https://img.youtube.com/vi/{vid}/0.jpg"
        url = f"https://www.youtube.com/watch?v={vid}"
        cells.append(
            f'<td><a href="{url}">'
            f'<img src="{thumb}" alt="{label}" width="300"/>'
            f"</a><br/><em>{label}</em></td>"
        )

    rows = []
    for i in range(0, len(cells), cols):
        rows.append("<tr>\n" + "\n".join(cells[i : i + cols]) + "\n</tr>")

    return "<table>\n" + "\n".join(rows) + "\n</table>"


# Videos hosted by the site (assets/videos/<name>.mp4 and <name>-poster.webp),
# with their caption per language. ha-reef-card keeps the same demos as animated
# WebP in doc/img/demo/, for the documentation GitHub shows.
SITE_VIDEOS = {
    "assisted-dosing": {
        "en": "Assisted dosing: KH, iodine and reef-colorimeter on three dosing pumps",
        "fr": "Dosage assisté : KH, iode et reef-colorimeter sur trois pompes doseuses",
        "de": "Assistierte Dosierung: KH, Iod und reef-colorimeter an drei Dosierpumpen",
        "es": "Dosificación asistida: KH, yodo y reef-colorimeter en tres bombas dosificadoras",
        "it": "Dosaggio assistito: KH, iodio e reef-colorimeter su tre pompe dosatrici",
        "pl": "Dozowanie wspomagane: KH, jod i reef-colorimeter na trzech pompach dozujących",
        "pt": "Dosagem assistida: KH, iodo e reef-colorimeter em três bombas doseadoras",
    },
    "aquarium-freshwater": {
        "en": "From a photo to a freshwater tank",
        "fr": "D'une photo à un bac d'eau douce",
        "de": "Vom Foto zum Süßwasserbecken",
        "es": "De una foto a un acuario de agua dulce",
        "it": "Da una foto a una vasca d'acqua dolce",
        "pl": "Od zdjęcia do akwarium słodkowodnego",
        "pt": "De uma foto a um aquário de água doce",
    },
    "aquarium-reef": {
        "en": "From a photo to a 2000 L reef",
        "fr": "D'une photo à un récifal de 2000 L",
        "de": "Vom Foto zum Riffbecken mit 2000 L",
        "es": "De una foto a un arrecife de 2000 L",
        "it": "Da una foto a una vasca di barriera da 2000 L",
        "pl": "Od zdjęcia do rafy 2000 L",
        "pt": "De uma foto a um recife de 2000 L",
    },
}


def site_video(name: str, lang: str) -> str:
    """A video of the site with its caption; nothing is loaded before a click."""
    base = f"assets/videos/{name}"
    return f"""<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="{base}-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="{base}.mp4" type="video/mp4">
</video>
<figcaption><em>{SITE_VIDEOS[name][lang]}</em></figcaption>
</figure>"""


def blueprints_section(lang: str) -> str:
    """The shared notification blueprints, filed under Infrastructure.

    Automations, so neither an integration nor a card.
    """
    title, body, install = BLUEPRINTS[lang]
    repo = "https://github.com/Elwinmage/ha-reef-blueprints"
    content = f"""#### 🐬 [ha-reef-blueprints]({repo})

**{title}**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)]({repo}/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

{body}

{install}"""
    return block("blueprints", content)


def colorimeter_section(lang: str) -> str:
    """The water-test reader: a device of its own, filed after the blueprints."""
    title, body, install = COLORIMETER[lang]
    repo = "https://github.com/Elwinmage/reef-colorimeter"
    content = f"""#### 🧪 [reef-colorimeter]({repo})

**{title}**

🚧 **{IN_DEVELOPMENT[lang]}**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)]({repo}/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

{body}

{install}"""
    return block("colorimeter", content)


def scrubber_section(lang: str) -> str:
    """The CO2 scrubber: printed parts and their monitoring, after the colorimeter."""
    title, body, install = SCRUBBER[lang]
    repo = "https://github.com/Elwinmage/reef-co2-scrubber"
    content = f"""#### 🫧 [reef-co2-scrubber]({repo})

**{title}**

🚧 **{IN_DEVELOPMENT[lang]}**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)]({repo}/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

{body}

{install}"""
    return block("scrubber", content)


def maintenance_section(lang: str) -> str:
    t = T[lang]
    repo = "https://github.com/Elwinmage/ha-reef-maintenance-component"
    body = f"""#### 🐙 [ha-reef-maintenance-component]({repo})

**{t["maint_title"]}**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)]({repo}/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)]({repo}/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

{t["maint_intro"]}

{t["maint_features"]}

- {t["maint_f1"]}
- {t["maint_f2"]}
- {t["maint_f3"]}
- {t["maint_f4"]}
- {t["maint_f5"]}

{t["install"]} {t["maint_install"]}"""
    return block("maintenance", body)


def reeftank_section(lang: str) -> str:
    """The aquarium integration, filed among the integrations.

    Its catalog repository is presented with it: it only ships data.
    """
    t = T[lang]
    repo = "https://github.com/Elwinmage/ha-reeftank-component"
    preview = (
        "https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/"
        "main/doc/img/preview.webp"
    )
    body = f"""#### 🐟 [ha-reeftank-component]({repo})

**{t["tank_title"]}**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)]({repo}/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)]({repo}/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="{preview}" width="70%" alt="ReefTank"/></p>

{t["tank_intro"]}

{site_video("aquarium-freshwater", lang)}

{site_video("aquarium-reef", lang)}

{t["maint_features"]}

- {t["tank_f1"]}
- {t["tank_f2"]}
- {t["tank_f3"]}
- {t["tank_f4"]}
- {t["tank_f5"]}
- {t["tank_f6"]}
- {t["tank_f7"]}
- {t["tank_f8"]}

{t["install"]} {t["tank_install"]}"""
    return block("reeftank", body)


def model_viewer(glb: str, title: str) -> str:
    """3D viewer of a model, same frame as the impeller tool.

    The model-viewer script is loaded once, by the hand-written entry above.
    """
    return f"""<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="{glb}"
                alt="{title}"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>"""


def models_section(lang: str, root: Path = Path("reeftank")) -> str:
    """The 3D models listed after the impeller tool."""
    parts = []
    for model in MODELS:
        texts = model["texts"].get(lang)
        if texts is None:
            if lang == "en":
                print(f"skipped model {model['url']}: no text yet")
            continue
        title, body = texts
        part = f"#### 📦 [*{title}*]({model['url']})\n\n{body}"
        if "heading" in model:
            part = f"### {model['heading'][lang]}\n\n{part}"
        if (root / model["glb"]).is_file():
            part += "\n\n" + model_viewer(model["glb"], title)
        parts.append(part)
    return block("skimmer-risers", "\n\n".join(parts))


def contact_section(lang: str) -> str:
    t = T[lang]
    # Discussions is a per-repo setting: two of them have the tab turned off,
    # so their link would 404. Point those at Issues until the tab is enabled,
    # then move them into the first list.
    with_discussions = [
        "ha-reefbeat-component",
        "ha-aquamedic-component",
        "ha-reef-card",
    ]
    with_issues_only = [
        "ha-reef-maintenance-component",
        "ha-reeftank-component",
        "reeftank-catalog",
        "reefbeatEnergyBackup",
        "ha-reef-blueprints",
        "reef-colorimeter",
        "reef-co2-scrubber",
    ]
    links = " · ".join(
        [f"[{r}]({DISCUSS.format(repo=r)})" for r in with_discussions]
        + [f"[{r}]({ISSUES.format(repo=r)})" for r in with_issues_only]
    )
    body = f"""## {t["contact_title"]}

- {t["contact_q"]} {links}
- {t["contact_b"]}
- {t["contact_s"]} [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)"""
    return block("contact", body)


def replace_table(text: str, name: str, heading: str, new: str, lang: str) -> str:
    """Swap the supported-devices table that follows one project heading.

    The table is found by its `**Supported devices:**` lead-in and runs to the
    first blank line after the last row, which is how every page is written.
    """
    if START.format(name=name) in text:
        pattern = re.compile(
            re.escape(START.format(name=name))
            + r".*?"
            + re.escape(END.format(name=name)),
            re.DOTALL,
        )
        return pattern.sub(lambda _: block(name, new), text, count=1)

    # Locate the table by its separator row rather than by the translated
    # lead-in: the pages do not all word that line the same way, and a
    # mismatch would silently skip the section.
    at = text.index(heading)
    sep = text.index("|---", at)
    lead = text.rindex("**", 0, text.rindex("**", 0, sep))
    end = text.index("\n\n", sep)
    return text[:lead] + block(name, new) + text[end:]


def restructure(text: str, lang: str) -> str:
    """Move the energy backup out of Integrations and into Infrastructure.

    It is a Raspberry Pi service, not a Home Assistant integration; filing it
    under Integrations was the one classification error on the site.
    """
    t = T[lang]
    if f"## 🔌 {t['infrastructure']}" in text:
        return text

    start = text.index("#### ⚡ [reefbeatEnergyBackup]")
    end = text.index("#### 🌊 [ha-aquamedic-component]")
    backup = text[start:end].rstrip().removesuffix("---").rstrip()

    text = text[:start] + text[end:]

    # Re-file it after the card section, before the 3D models.
    models = re.search(r"^## 📐 ", text, re.MULTILINE)
    assert models, "3D models heading not found"
    header = f"## 🔌 {t['infrastructure']}\n\n---\n\n"
    return (
        text[: models.start()]
        + header
        + backup
        + "\n\n---\n\n"
        + text[models.start() :]
    )


def apply(lang: str) -> None:
    path = Path("reeftank") / PAGES[lang]
    text = path.read_text(encoding="utf-8")
    t = T[lang]

    text = restructure(text, lang)

    # Project flower: right above the table of contents. It adds no heading,
    # so the table of contents stays the same. Pages without texts yet get none.
    flower = flower_html(lang)
    if flower is not None:
        start = START.format(name="flower")
        if start in text:
            pattern = re.compile(
                re.escape(start) + r".*?" + re.escape(END.format(name="flower")),
                re.DOTALL,
            )
            text = pattern.sub(lambda _: block("flower", flower), text, count=1)
        else:
            anchor = "{% include toc-generator.html %}"
            assert anchor in text, f"{lang}: table of contents not found"
            text = text.replace(anchor, block("flower", flower) + "\n\n" + anchor, 1)

    text = replace_table(
        text, "beat-devices", "#### 🐠 [ha-reefbeat-component]", beat_table(lang), lang
    )
    text = replace_table(
        text, "aqua-devices", "#### 🌊 [ha-aquamedic-component]", aqua_table(lang), lang
    )
    text = replace_table(
        text, "card-devices", "#### 🪸 [ha-reef-card]", card_table(lang), lang
    )

    # VSON: cloud feeders, inserted after the Aqua Medic integration.
    vstart = START.format(name="vson")
    if vstart in text:
        pattern = re.compile(
            re.escape(vstart) + r".*?" + re.escape(END.format(name="vson")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: vson_section(lang), text, count=1)
    else:
        anchor = END.format(name="aqua-devices")
        assert anchor in text, f"{lang}: aqua-devices block not found"
        idx = text.index(anchor) + len(anchor)
        hr = text.index("---", idx)
        cut = text.index("\n", hr) + 1
        text = text[:cut] + "\n" + vson_section(lang) + "\n\n---\n" + text[cut:]

    # Card demo videos: generated gallery replaces the static HTML table.
    videos_html = card_videos(lang) + "\n\n" + site_video("assisted-dosing", lang)
    if START.format(name="card-videos") in text:
        pattern = re.compile(
            re.escape(START.format(name="card-videos"))
            + r".*?"
            + re.escape(END.format(name="card-videos")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: block("card-videos", videos_html), text, count=1)
    else:
        # First run: find the existing static <table> with youtube thumbnails
        # and replace it with the generated block.
        yt_table = re.search(
            r"<table>\s*<tr>\s*<td><a href=\"https://www\.youtube\.com/watch\?v=.*?"
            r"</table>",
            text,
            re.DOTALL,
        )
        if yt_table:
            text = (
                text[: yt_table.start()]
                + block("card-videos", videos_html)
                + text[yt_table.end() :]
            )

    # Maintenance goes last among the integrations, right before the cards.
    if START.format(name="maintenance") in text:
        pattern = re.compile(
            re.escape(START.format(name="maintenance"))
            + r".*?"
            + re.escape(END.format(name="maintenance")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: maintenance_section(lang), text, count=1)
    else:
        anchor = f"### {t['cards']}\n"
        assert anchor in text, f"{lang}: cards heading not found"
        text = text.replace(
            anchor, maintenance_section(lang) + "\n\n---\n\n" + anchor, 1
        )

    # ReefTank: after the maintenance integration, before the cards.
    start = START.format(name="reeftank")
    if start in text:
        pattern = re.compile(
            re.escape(start) + r".*?" + re.escape(END.format(name="reeftank")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: reeftank_section(lang), text, count=1)
    else:
        anchor = END.format(name="maintenance")
        text = text.replace(anchor, anchor + "\n\n---\n\n" + reeftank_section(lang), 1)

    # Blueprints: filed under Infrastructure, before the 3D models.
    if START.format(name="blueprints") in text:
        pattern = re.compile(
            re.escape(START.format(name="blueprints"))
            + r".*?"
            + re.escape(END.format(name="blueprints")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: blueprints_section(lang), text, count=1)
    else:
        at = re.search(r"^## 📐 ", text, re.MULTILINE)
        assert at, f"{lang}: 3D models heading not found"
        text = (
            text[: at.start()]
            + blueprints_section(lang)
            + "\n\n---\n\n"
            + text[at.start() :]
        )

    # The colorimeter: right after the blueprints, before the 3D models.
    if START.format(name="colorimeter") in text:
        pattern = re.compile(
            re.escape(START.format(name="colorimeter"))
            + r".*?"
            + re.escape(END.format(name="colorimeter")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: colorimeter_section(lang), text, count=1)
    else:
        at = re.search(r"^## 📐 ", text, re.MULTILINE)
        assert at, f"{lang}: 3D models heading not found"
        text = (
            text[: at.start()]
            + colorimeter_section(lang)
            + "\n\n---\n\n"
            + text[at.start() :]
        )

    # The CO2 scrubber: right after the colorimeter, before the 3D models.
    if START.format(name="scrubber") in text:
        pattern = re.compile(
            re.escape(START.format(name="scrubber"))
            + r".*?"
            + re.escape(END.format(name="scrubber")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: scrubber_section(lang), text, count=1)
    else:
        at = re.search(r"^## 📐 ", text, re.MULTILINE)
        assert at, f"{lang}: 3D models heading not found"
        text = (
            text[: at.start()]
            + scrubber_section(lang)
            + "\n\n---\n\n"
            + text[at.start() :]
        )

    # 3D models: at the end of the 3D models section, after the impeller tool.
    start = START.format(name="skimmer-risers")
    if start in text:
        pattern = re.compile(
            re.escape(start) + r".*?" + re.escape(END.format(name="skimmer-risers")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: models_section(lang), text, count=1)
    else:
        at = re.search(r"^## 📐 ", text, re.MULTILINE)
        assert at, f"{lang}: 3D models heading not found"
        end = text.index("\n---\n", at.end())
        text = text[:end] + "\n\n" + models_section(lang) + "\n" + text[end:]

    # Contact: every project has its own tracker.
    if START.format(name="contact") in text:
        pattern = re.compile(
            re.escape(START.format(name="contact"))
            + r".*?"
            + re.escape(END.format(name="contact")),
            re.DOTALL,
        )
        text = pattern.sub(lambda _: contact_section(lang), text, count=1)
    else:
        at = re.search(r"^## 💬 ", text, re.MULTILINE)
        assert at, f"{lang}: contact heading not found"
        text = text[: at.start()] + contact_section(lang) + "\n"

    path.write_text(text, encoding="utf-8")
    print("updated", path)


def _set_video(text: str, index: int, vid: str) -> str:
    """Put *vid* into the video link number *index* of *text*, if present.

    Only that link changes, so a page showing several videos keeps the
    others.
    """
    links = list(_VIDEO_LINK.finditer(text))
    if index >= len(links):
        return text
    m = links[index]
    return (
        text[: m.start()] + f"{m.group(1)}{vid}{m.group(2)}{vid}" + text[m.end() :]
    )


def card_video_pages(card: Path = Path("ha-reef-card")) -> None:
    """Put the published video ids into the card documentation pages.

    Each page shows one video, at its top. Pages of a video without an id
    yet are left as they are.
    """
    if not (card / "doc").is_dir():
        print(f"skipped card video links: {card}/doc not found")
        return
    for vid, key in CARD_VIDEOS:
        if vid is None:
            continue
        for entry in CARD_VIDEO_PAGES.get(key, []):
            slug, index = entry if isinstance(entry, tuple) else (entry, 0)
            pages = [card / "doc" / "en" / f"{slug}.md"]
            pages += sorted((card / "doc").glob(f"*/{slug}.*.md"))
            for page in pages:
                if not page.is_file():
                    continue
                text = page.read_text(encoding="utf-8")
                new = _set_video(text, index, vid)
                if new != text:
                    page.write_text(new, encoding="utf-8")
                    print("updated", page)


def readme_videos(root: Path = Path(".")) -> None:
    """Put the demo gallery of each repository into its READMEs.

    Replaced between its demo-videos markers; on a first run, inserted right
    before the Related projects block (ecosystem markers, present in every
    language). A README holding neither is left alone.
    """
    eco = "<!-- ecosystem:start -->"
    for repo, keys in README_VIDEOS.items():
        base = root / repo
        if not base.is_dir():
            print(f"skipped {repo} videos: {base} not found")
            continue
        for lang in README_LANGS:
            page = (
                base / "README.md"
                if lang == "en"
                else base / "doc" / lang / f"README.{lang}.md"
            )
            if not page.is_file():
                continue
            gallery = card_videos(lang, keys)
            if not gallery:
                continue
            content = block(
                "demo-videos", f"## 🎬 {README_VIDEO_TITLE[lang]}\n\n{gallery}"
            )
            text = page.read_text(encoding="utf-8")
            start = START.format(name="demo-videos")
            if start in text:
                pattern = re.compile(
                    re.escape(start)
                    + r".*?"
                    + re.escape(END.format(name="demo-videos")),
                    re.DOTALL,
                )
                new = pattern.sub(lambda _: content, text, count=1)
            elif eco in text:
                new = text.replace(eco, content + "\n\n" + eco, 1)
            else:
                print(f"skipped {page}: no ecosystem block")
                continue
            if new != text:
                page.write_text(new, encoding="utf-8")
                print("updated", page)


def main() -> None:
    for lang in LANGS:
        apply(lang)
    card_video_pages()
    readme_videos()


if __name__ == "__main__":
    sys.exit(main())
