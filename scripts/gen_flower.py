#!/usr/bin/env python3
"""Build the interactive project flower of the site, and its README image.

This file is the single source for the flower: the projects, their order,
links, relations and short texts. It provides:

  * site_html(), injected into the pages by gen_site.py;
  * README_IMAGE, shown above the Related projects table by gen_ecosystem.py;
  * the static assets of assets/flower/, when run as a script, among them an
    animated SVG: a README can show one as an image, but GitHub strips anything
    that would let it react to the mouse, so it plays on its own.

Usage, from the directory holding every checkout side by side::

    python3 reeftank/scripts/gen_flower.py

Adding a project: add it to PROJECTS, then give it a text in every language of
FLOWER_TEXT. gen_ecosystem.py refuses to run when its REPOS and PROJECTS differ.

The CSS and JS live in _includes/ecosystem-flower.html.
"""

from __future__ import annotations

import base64
import math
import sys
from html import escape
from pathlib import Path

GH = "https://github.com/Elwinmage/{repo}"
ASSETS = Path("assets/flower")

# Served from main: an image shared by ten repositories cannot be relative.
# A new version therefore only shows in the READMEs once merged.
README_IMAGE = (
    "https://raw.githubusercontent.com/Elwinmage/reeftank/main/"
    "assets/flower/ecosystem-flower.png"
)
README_IMAGE_ALT = "ReefTech project ecosystem"
README_IMAGE_WIDTH = 480

# Distance from the center to an icon, in % of the flower. Larger would push
# the labels of the bottom petals out of the box.
RADIUS = 36.0

# Width of an icon, as a share of the flower: with more petals it has to
# shrink, or an icon covers the label of its neighbour. Same value as --w in
# _includes/ecosystem-flower.html.
ICON_SIZE = 0.16

THUMB_SIZE = 192

# Animated SVG: one step showing the whole flower, then one per project.
SVG_STEP_SECONDS = 2.2
SVG_SIZE = 960
SVG_FONT = "'Segoe UI',Helvetica,Arial,sans-serif"

# White label text sits on these: keep a contrast of at least 4.5:1.
COLORS = {
    "display": "#0f7f47",
    "integration": "#1e6bb8",
    "infrastructure": "#a86a00",
    "content": "#c8431f",
}

# Clockwise from the top. Families stay contiguous, and neighbours are related
# where possible, so the ring reads as a map rather than a list. "url" is the
# click target: point it at a site anchor to keep visitors on the site.
PROJECTS: dict[str, dict[str, str]] = {
    "ha-reef-card": {"label": "Reef Card", "family": "display"},
    "ha-reefbeat-component": {"label": "ReefBeat", "family": "integration"},
    "ha-aquamedic-component": {"label": "Aqua Medic", "family": "integration"},
    "ha-vson-component": {"label": "VSON", "family": "integration"},
    "ha-reef-maintenance-component": {
        "label": "Maintenance",
        "family": "integration",
    },
    # A device rather than an integration, filed with them: it brings the
    # water tests into Home Assistant
    "reef-colorimeter": {"label": "Colorimeter", "family": "integration"},
    # On its own, with its card and its blueprint: no relation below
    "reef-co2-scrubber": {"label": "CO₂ Scrubber", "family": "integration"},
    "ha-reef-blueprints": {"label": "Blueprints", "family": "infrastructure"},
    "reefbeatEnergyBackup": {"label": "Energy Backup", "family": "infrastructure"},
    "reeftank-catalog": {"label": "Catalog", "family": "content"},
    "ha-reeftank-component": {"label": "ReefTank", "family": "content"},
}
for _repo, _project in PROJECTS.items():
    _project.setdefault("url", GH.format(repo=_repo))

# Which projects light up together. Undirected: mirrors the "Works with"
# column of the Related projects table.
RELATIONS = [
    ("ha-reef-card", "ha-reefbeat-component"),
    ("ha-reef-card", "ha-aquamedic-component"),
    ("ha-reef-card", "ha-vson-component"),
    ("ha-reef-card", "ha-reef-maintenance-component"),
    ("ha-reef-card", "ha-reeftank-component"),
    ("ha-reef-card", "reefbeatEnergyBackup"),
    ("ha-reefbeat-component", "ha-reef-blueprints"),
    ("ha-aquamedic-component", "ha-reef-blueprints"),
    ("ha-vson-component", "ha-reef-blueprints"),
    ("ha-reef-maintenance-component", "ha-reef-blueprints"),
    ("ha-reefbeat-component", "reefbeatEnergyBackup"),
    ("ha-reeftank-component", "reeftank-catalog"),
    ("reef-colorimeter", "ha-reeftank-component"),
    ("reef-colorimeter", "ha-reefbeat-component"),
    ("reef-colorimeter", "ha-aquamedic-component"),
]

# A page gets its flower once its language is listed here.
FLOWER_TEXT: dict[str, dict[str, str]] = {
    "en": {
        "title": "ReefTech",
        "hint": "Eleven projects that fit together. Each one also works on its own.",
        "open": "Open project",
        "nav": "ReefTech projects",
        "ha-reef-card": (
            "Interactive view of every device on your dashboard, and the only "
            "way to edit advanced schedules."
        ),
        "ha-reefbeat-component": (
            "Red Sea ReefBeat devices in Home Assistant, controlled locally "
            "with no cloud."
        ),
        "ha-aquamedic-component": (
            "Aqua Medic wavemakers, return, skimmer and dosing pumps in "
            "Home Assistant, through the Gizwits cloud API."
        ),
        "ha-vson-component": (
            "VSON automatic fish feeders in Home Assistant through the VSON "
            "cloud, or fully local by reflashing the feeder with ESPHome."
        ),
        "ha-reef-maintenance-component": (
            "Cleaning and wear tracking for the equipment Home Assistant "
            "cannot talk to."
        ),
        "ha-reef-blueprints": (
            "Shared automations: alerts for overdue maintenance and "
            "unreachable devices, a heater test and a relay watch."
        ),
        "reefbeatEnergyBackup": (
            "Battery backup for outages, slowing your pumps progressively as "
            "the charge drops."
        ),
        "reeftank-catalog": (
            "Fish, corals and textures of the aquarium card, kept up to date "
            "automatically."
        ),
        "ha-reeftank-component": (
            "A living picture of your tank: your photo, your real lamps, "
            "animated fish and corals."
        ),
        "reef-colorimeter": (
            "Reads your water tests by photo and records them, with the dose "
            "your pumps propose."
        ),
        "reef-co2-scrubber": (
            "Raises the pH by taking the CO₂ out of the skimmer's air, watched "
            "from Home Assistant. In development."
        ),
    },
    "fr": {
        "title": "ReefTech",
        "hint": "Onze projets qui s'emboîtent. Chacun fonctionne aussi seul.",
        "open": "Ouvrir le projet",
        "nav": "Projets ReefTech",
        "ha-reef-card": "La carte Lovelace de tout l'écosystème récifal, et le seul moyen d'éditer les programmes avancés.",
        "ha-reefbeat-component": "Les appareils Red Sea ReefBeat dans Home Assistant, en local et sans cloud.",
        "ha-aquamedic-component": "Pompes de brassage, de remontée, doseuses et écumeurs Aqua Medic, via l'API Gizwits.",
        "ha-vson-component": "Distributeurs de nourriture VSON, par le cloud du fabricant ou en local après reflashage en ESPHome.",
        "ha-reef-maintenance-component": "Nettoyage et usure des équipements auxquels Home Assistant ne sait pas parler.",
        "reef-colorimeter": "Lit les tests d'eau colorimétriques à la place de l'œil, dans une chambre imprimée en 3D, et rapporte la nouvelle dose que proposent les pompes doseuses. En cours de développement.",
        "reef-co2-scrubber": "Remonte le pH en retirant le CO₂ de l'air de l'écumeur, avec un suivi dans Home Assistant. En cours de développement.",
        "ha-reef-blueprints": "Automatisations partagées : entretien en retard, appareil injoignable, test de chauffage.",
        "reefbeatEnergyBackup": "Service sur Raspberry Pi qui tient le matériel vital du bac pendant une coupure de courant.",
        "reeftank-catalog": "Les fiches de poissons, d'invertébrés et de plantes utilisées par la vue aquarium.",
        "ha-reeftank-component": "Le bac lui-même : scènes, vivant et suivi des paramètres de l'eau.",
    },
    "de": {
        "title": "ReefTech",
        "hint": "Elf Projekte, die ineinandergreifen. Jedes funktioniert auch allein.",
        "open": "Projekt öffnen",
        "nav": "ReefTech-Projekte",
        "ha-reef-card": "Die Lovelace-Karte für das gesamte Riff-Ökosystem und der einzige Weg, erweiterte Programme zu bearbeiten.",
        "ha-reefbeat-component": "Die Red-Sea-ReefBeat-Geräte in Home Assistant, lokal und ohne Cloud.",
        "ha-aquamedic-component": "Strömungspumpen, Rückförderpumpen, Dosierpumpen und Abschäumer von Aqua Medic, über die Gizwits-API.",
        "ha-vson-component": "VSON-Futterautomaten, über die Hersteller-Cloud oder lokal nach dem Umflashen auf ESPHome.",
        "ha-reef-maintenance-component": "Reinigung und Verschleiß der Geräte, mit denen Home Assistant nicht sprechen kann.",
        "reef-colorimeter": "Liest kolorimetrische Wassertests anstelle des Auges, in einer 3D-gedruckten Kammer, und bringt die neue Dosis, die die Dosierpumpen vorschlagen. In Entwicklung.",
        "reef-co2-scrubber": "Hebt den pH-Wert, indem es der Luft des Abschäumers CO₂ entzieht, mit Überwachung in Home Assistant. In Entwicklung.",
        "ha-reef-blueprints": "Gemeinsame Automatisierungen: überfällige Wartung, nicht erreichbares Gerät, Heizungstest.",
        "reefbeatEnergyBackup": "Dienst auf einem Raspberry Pi, der die lebenswichtige Technik des Beckens bei einem Stromausfall am Laufen hält.",
        "reeftank-catalog": "Die Steckbriefe von Fischen, Wirbellosen und Pflanzen, die die Aquarienansicht verwendet.",
        "ha-reeftank-component": "Das Becken selbst: Szenen, Besatz und Überwachung der Wasserwerte.",
    },
    "es": {
        "title": "ReefTech",
        "hint": "Once proyectos que encajan entre sí. Cada uno funciona también por su cuenta.",
        "open": "Abrir el proyecto",
        "nav": "Proyectos ReefTech",
        "ha-reef-card": "La tarjeta Lovelace de todo el ecosistema de arrecife, y la única forma de editar los programas avanzados.",
        "ha-reefbeat-component": "Los aparatos Red Sea ReefBeat en Home Assistant, en local y sin nube.",
        "ha-aquamedic-component": "Bombas de movimiento, de retorno, dosificadoras y skimmers Aqua Medic, mediante la API de Gizwits.",
        "ha-vson-component": "Comederos automáticos VSON, a través de la nube del fabricante o en local tras reflashearlos con ESPHome.",
        "ha-reef-maintenance-component": "Limpieza y desgaste de los equipos con los que Home Assistant no sabe hablar.",
        "reef-colorimeter": "Lee los test de agua colorimétricos en lugar del ojo, en una cámara impresa en 3D, y trae la nueva dosis que proponen las bombas dosificadoras. En desarrollo.",
        "reef-co2-scrubber": "Sube el pH retirando el CO₂ del aire del skimmer, con seguimiento en Home Assistant. En desarrollo.",
        "ha-reef-blueprints": "Automatizaciones compartidas: mantenimiento atrasado, aparato inaccesible, prueba del calentador.",
        "reefbeatEnergyBackup": "Servicio en Raspberry Pi que mantiene el equipo vital del acuario durante un corte de luz.",
        "reeftank-catalog": "Las fichas de peces, invertebrados y plantas que usa la vista del acuario.",
        "ha-reeftank-component": "El propio acuario: escenas, seres vivos y seguimiento de los parámetros del agua.",
    },
    "it": {
        "title": "ReefTech",
        "hint": "Undici progetti che si incastrano tra loro. Ognuno funziona anche da solo.",
        "open": "Apri il progetto",
        "nav": "Progetti ReefTech",
        "ha-reef-card": "La card Lovelace di tutto l'ecosistema di barriera, e l'unico modo per modificare i programmi avanzati.",
        "ha-reefbeat-component": "I dispositivi Red Sea ReefBeat in Home Assistant, in locale e senza cloud.",
        "ha-aquamedic-component": "Pompe di movimento, di risalita, dosatrici e schiumatoi Aqua Medic, tramite l'API Gizwits.",
        "ha-vson-component": "Mangiatoie automatiche VSON, tramite il cloud del produttore o in locale dopo il reflash con ESPHome.",
        "ha-reef-maintenance-component": "Pulizia e usura delle apparecchiature con cui Home Assistant non sa parlare.",
        "reef-colorimeter": "Legge i test colorimetrici dell'acqua al posto dell'occhio, in una camera stampata in 3D, e riporta la nuova dose proposta dalle pompe dosatrici. In fase di sviluppo.",
        "reef-co2-scrubber": "Alza il pH togliendo la CO₂ dall'aria dello schiumatoio, con monitoraggio in Home Assistant. In fase di sviluppo.",
        "ha-reef-blueprints": "Automazioni condivise: manutenzione in ritardo, dispositivo irraggiungibile, test del riscaldatore.",
        "reefbeatEnergyBackup": "Servizio su Raspberry Pi che tiene in funzione l'attrezzatura vitale della vasca durante un'interruzione di corrente.",
        "reeftank-catalog": "Le schede di pesci, invertebrati e piante usate dalla vista dell'acquario.",
        "ha-reeftank-component": "La vasca stessa: scene, organismi e monitoraggio dei parametri dell'acqua.",
    },
    "pl": {
        "title": "ReefTech",
        "hint": "Jedenaście projektów, które się uzupełniają. Każdy działa też samodzielnie.",
        "open": "Otwórz projekt",
        "nav": "Projekty ReefTech",
        "ha-reef-card": "Karta Lovelace całego ekosystemu rafowego i jedyny sposób na edycję zaawansowanych programów.",
        "ha-reefbeat-component": "Urządzenia Red Sea ReefBeat w Home Assistant, lokalnie i bez chmury.",
        "ha-aquamedic-component": "Pompy cyrkulacyjne, powrotne i dozujące oraz odpieniacze Aqua Medic, przez API Gizwits.",
        "ha-vson-component": "Karmniki VSON, przez chmurę producenta lub lokalnie po wgraniu ESPHome.",
        "ha-reef-maintenance-component": "Czyszczenie i zużycie sprzętu, z którym Home Assistant nie potrafi rozmawiać.",
        "reef-colorimeter": "Odczytuje kolorymetryczne testy wody zamiast oka, w komorze wydrukowanej w 3D, i podaje nową dawkę proponowaną przez pompy dozujące. W trakcie tworzenia.",
        "reef-co2-scrubber": "Podnosi pH, usuwając CO₂ z powietrza odpieniacza, z nadzorem w Home Assistant. W trakcie tworzenia.",
        "ha-reef-blueprints": "Wspólne automatyzacje: zaległa konserwacja, nieosiągalne urządzenie, test grzałki.",
        "reefbeatEnergyBackup": "Usługa na Raspberry Pi, która podtrzymuje kluczowy sprzęt akwarium podczas awarii zasilania.",
        "reeftank-catalog": "Karty ryb, bezkręgowców i roślin używane przez widok akwarium.",
        "ha-reeftank-component": "Samo akwarium: sceny, obsada i śledzenie parametrów wody.",
    },
    "pt": {
        "title": "ReefTech",
        "hint": "Onze projetos que se encaixam. Cada um funciona também sozinho.",
        "open": "Abrir o projeto",
        "nav": "Projetos ReefTech",
        "ha-reef-card": "O cartão Lovelace de todo o ecossistema de recife, e a única forma de editar os programas avançados.",
        "ha-reefbeat-component": "Os aparelhos Red Sea ReefBeat no Home Assistant, em local e sem cloud.",
        "ha-aquamedic-component": "Bombas de circulação, de retorno, doseadoras e escumadores Aqua Medic, através da API Gizwits.",
        "ha-vson-component": "Alimentadores automáticos VSON, pela cloud do fabricante ou em local depois de reprogramados com ESPHome.",
        "ha-reef-maintenance-component": "Limpeza e desgaste dos equipamentos com que o Home Assistant não sabe falar.",
        "reef-colorimeter": "Lê os testes de água colorimétricos no lugar do olho, numa câmara impressa em 3D, e traz a nova dose proposta pelas bombas doseadoras. Em desenvolvimento.",
        "reef-co2-scrubber": "Sobe o pH retirando o CO₂ do ar do escumador, com acompanhamento no Home Assistant. Em desenvolvimento.",
        "ha-reef-blueprints": "Automatizações partilhadas: manutenção em atraso, aparelho inacessível, teste do aquecedor.",
        "reefbeatEnergyBackup": "Serviço em Raspberry Pi que mantém o equipamento vital do aquário durante um corte de energia.",
        "reeftank-catalog": "As fichas de peixes, invertebrados e plantas usadas pela vista do aquário.",
        "ha-reeftank-component": "O próprio aquário: cenas, seres vivos e acompanhamento dos parâmetros da água.",
    },
}


def related(repo: str) -> list[str]:
    """Every project lit together with this one."""
    out = [b for a, b in RELATIONS if a == repo]
    out += [a for a, b in RELATIONS if b == repo]
    return out


def angle(index: int) -> float:
    """Clockwise angle of a petal, in degrees, 0 being the top."""
    return index * 360 / len(PROJECTS)


def center_of(index: int) -> tuple[float, float]:
    """Center of an icon, in % of the flower."""
    rad = math.radians(angle(index))
    return 50 + RADIUS * math.sin(rad), 50 - RADIUS * math.cos(rad)


def site_html(lang: str) -> str | None:
    """Render the flower for one page, or None if it has no texts yet."""
    t = FLOWER_TEXT.get(lang)
    if t is None:
        return None

    lines = [
        "{% include ecosystem-flower.html %}",
        "",
        f'<nav class="eco-flower" aria-label="{escape(t["nav"])}"'
        f' data-open="{escape(t["open"])}" data-hint="{escape(t["hint"])}">',
        '  <div class="eco-center">',
        f"    <strong>{escape(t['title'])}</strong>",
        f"    <span>{escape(t['hint'])}</span>",
        "  </div>",
    ]
    for index, (repo, project) in enumerate(PROJECTS.items()):
        x, y = center_of(index)
        src = f"{{{{ '/assets/flower/{repo}.webp' | relative_url }}}}"
        style = (
            f"--a:{angle(index):g}deg;--x:{x:.2f}%;--y:{y:.2f}%;"
            f"--c:{COLORS[project['family']]}"
        )
        lines += [
            f'  <a class="eco-petal" href="{escape(project["url"])}"'
            f' data-repo="{repo}" data-links="{" ".join(related(repo))}"'
            f' style="{style}">',
            f'    <img src="{src}" width="{THUMB_SIZE}" height="{THUMB_SIZE}"'
            ' alt="" loading="lazy" />',
            f'    <span class="eco-name">{escape(project["label"])}</span>',
            f'    <span class="eco-text"><strong>{repo}</strong>'
            f"<span>{escape(t[repo])}</span></span>",
            "  </a>",
        ]
    lines.append("</nav>")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Static assets. Pillow is imported here so that gen_site.py and
# gen_ecosystem.py keep working without it.
# --------------------------------------------------------------------------


def load_font(size: int):
    from PIL import ImageFont

    for name in (
        "DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "LiberationSans-Bold.ttf",
        "arialbd.ttf",
        "Arial Bold.ttf",
    ):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def rounded_icon(path: Path, size: int):
    """Load an icon cropped to its circle.

    Some icons are transparent outside the circle, others are opaque: the
    mask gives them all the same outline.
    """
    from PIL import Image, ImageDraw

    icon = Image.open(path).convert("RGBA")
    scale = 4
    mask = Image.new("L", (size * scale, size * scale), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * scale - 1, size * scale - 1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    icon = icon.resize((size, size), Image.LANCZOS)
    alpha = Image.composite(icon.getchannel("A"), Image.new("L", icon.size, 0), mask)
    icon.putalpha(alpha)
    return icon


def thumbnails(root: Path, out: Path) -> None:
    for repo in PROJECTS:
        target = out / f"{repo}.webp"
        rounded_icon(root / repo / "icon.png", THUMB_SIZE).save(
            target, "WEBP", quality=82, method=6
        )
        print("updated", target)


def readme_image(root: Path, out: Path) -> None:
    """Draw the flower as one transparent PNG.

    Labels sit on their own colored pills and the center on a white disc, so
    the image reads on the light and dark themes of GitHub alike.
    """
    from PIL import Image, ImageColor, ImageDraw

    final = 960
    scale = 2
    size = final * scale
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))

    # Petals, drawn pointing up from the center and rotated in place.
    pw, ph = int(size * 0.21), int(size * 0.47)
    for index, project in enumerate(PROJECTS.values()):
        color = ImageColor.getrgb(COLORS[project["family"]])
        layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        left = (size - pw) // 2
        top = size // 2 - ph
        ImageDraw.Draw(layer).ellipse(
            (left, top, left + pw, size // 2 + pw // 4), fill=(*color, 70)
        )
        layer = layer.rotate(-angle(index), Image.BICUBIC)
        canvas = Image.alpha_composite(canvas, layer)

    draw = ImageDraw.Draw(canvas)
    icon_size = int(size * ICON_SIZE)
    ring = int(size * 0.007)
    label_font = load_font(int(size * 0.0235))
    for index, (repo, project) in enumerate(PROJECTS.items()):
        x, y = center_of(index)
        cx, cy = int(size * x / 100), int(size * y / 100)
        half = icon_size // 2
        color = COLORS[project["family"]]
        draw.ellipse(
            (cx - half - ring, cy - half - ring, cx + half + ring, cy + half + ring),
            fill=color,
        )
        icon = rounded_icon(root / repo / "icon.png", icon_size)
        canvas.alpha_composite(icon, (cx - half, cy - half))

        # Labels overlap the bottom of the icon: at this size there is no room
        # below it, and the icons look alike without them.
        label = project["label"]
        box = draw.textbbox((0, 0), label, font=label_font)
        tw, th = box[2] - box[0], box[3] - box[1]
        pad_x, pad_y = int(size * 0.012), int(size * 0.006)
        top = cy + half - th // 2 - pad_y
        draw.rounded_rectangle(
            (
                cx - tw // 2 - pad_x,
                top,
                cx + tw // 2 + pad_x,
                top + th + 2 * pad_y,
            ),
            radius=(th + 2 * pad_y) // 2,
            fill=color,
        )
        draw.text(
            (cx - tw // 2 - box[0], top + pad_y - box[1]),
            label,
            font=label_font,
            fill="white",
        )

    half = int(size * 0.14)
    mid = size // 2
    draw.ellipse(
        (mid - half, mid - half, mid + half, mid + half),
        fill="white",
        outline="#dce6f0",
        width=scale * 2,
    )
    title = "ReefTech"
    title_font = load_font(int(size * 0.042))
    box = draw.textbbox((0, 0), title, font=title_font)
    draw.text(
        (mid - (box[2] - box[0]) // 2 - box[0], mid - (box[3] - box[1]) // 2 - box[1]),
        title,
        font=title_font,
        fill="#155799",
    )

    target = out / "ecosystem-flower.png"
    canvas.resize((final, final), Image.LANCZOS).save(target, optimize=True)
    print("updated", target)


def svg_keyframes(name: str, values: list[str]) -> str:
    """One @keyframes rule holding each step's value, with a short fade.

    values[step] is a CSS declaration; the first one is also the loop point.
    """
    fade = 0.4 / (len(values) * SVG_STEP_SECONDS) * 100
    width = 100 / len(values)
    stops = [f"0%,{width - fade:.2f}%{{{values[0]}}}"]
    for step, value in enumerate(values[1:], 1):
        begin, end = step * width, (step + 1) * width - fade
        stops.append(f"{begin:.2f}%,{end:.2f}%{{{value}}}")
    stops.append(f"100%{{{values[0]}}}")
    return f"@keyframes {name}{{{''.join(stops)}}}"


def animated_svg(out: Path) -> None:
    """Draw the flower as a self-contained animated SVG.

    The thumbnails must exist: an SVG shown as an image cannot load anything,
    so they are embedded. Text is limited to names, which need no translation.
    The first frame of the CSS is the whole flower, which is also what shows
    when animations are off.
    """
    repos = list(PROJECTS)
    size = SVG_SIZE
    mid = size / 2
    half = size * ICON_SIZE / 2
    duration = (len(repos) + 1) * SVG_STEP_SECONDS

    css = [
        f"text{{font-family:{SVG_FONT};font-weight:700;text-anchor:middle}}",
        ".p{transform-box:fill-box;transform-origin:center}",
    ]
    petals, icons, names = [], [], []
    for index, repo in enumerate(repos):
        lit = set(related(repo))
        scale, shape, icon, name = ["transform:none"], ["opacity:.16"], [], []
        icon.append("opacity:1")
        name.append("opacity:0")
        # A project is lit when it is shown, or when the one shown relates to it.
        for shown in repos:
            current = shown == repo
            linked = shown in lit
            scale.append(f"transform:scale({1.14 if current else 1})")
            shape.append(f"opacity:{0.34 if current or linked else 0.06}")
            icon.append(f"opacity:{1 if current or linked else 0.35}")
            name.append(f"opacity:{1 if current else 0}")
        css.append(svg_keyframes(f"s{index}", shape))
        css.append(svg_keyframes(f"i{index}", icon))
        css.append(svg_keyframes(f"z{index}", scale))
        css.append(svg_keyframes(f"n{index}", name))
        for kind, opening in (("s", "#e"), ("i", "#g"), ("z", "#p"), ("n", "#t")):
            css.append(
                f"{opening}{index}{{animation:{kind}{index} {duration:g}s infinite}}"
            )

        project = PROJECTS[repo]
        color = COLORS[project["family"]]
        x, y = center_of(index)
        cx, cy = size * x / 100, size * y / 100
        data = base64.b64encode((out / f"{repo}.webp").read_bytes()).decode()
        label = project["label"]
        # No font metrics here: wide enough for the widest of the fallbacks.
        pill = len(label) * 12.5 + 28
        petals.append(
            f'<ellipse id="e{index}" cx="{mid:g}" cy="280" rx="101" ry="250"'
            f' fill="{color}" opacity=".16"'
            f' transform="rotate({angle(index):g} {mid:g} {mid:g})"/>'
        )
        icons.append(
            f'<g id="g{index}"><g id="p{index}" class="p">'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{half + 7:g}" fill="{color}"/>'
            f'<image x="{cx - half:.1f}" y="{cy - half:.1f}" width="{2 * half:g}"'
            f' height="{2 * half:g}" href="data:image/webp;base64,{data}"/>'
            f'<rect x="{cx - pill / 2:.1f}" y="{cy + half - 16:.1f}"'
            f' width="{pill:g}" height="32" rx="16" fill="{color}"/>'
            f'<text x="{cx:.1f}" y="{cy + half + 7:.1f}" font-size="20"'
            f' fill="#fff">{escape(label)}</text></g></g>'
        )
        names.append(
            f'<g id="t{index}" opacity="0" fill="{color}">'
            f'<text x="{mid:g}" y="{mid + 2:g}" font-size="38">{escape(label)}</text>'
            f'<text x="{mid:g}" y="{mid + 34:g}" font-size="15.5"'
            f' fill-opacity=".85">{repo}</text></g>'
        )

    # Not "title": preview sanitizers drop any id named after a property of
    # document, which would leave this text on screen for the whole cycle.
    css.append(svg_keyframes("brand", ["opacity:1"] + ["opacity:0"] * len(repos)))
    css.append(f"#brand{{animation:brand {duration:g}s infinite}}")
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}}")

    svg = "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}"'
            f' width="{size}" height="{size}" role="img"'
            f' aria-label="{README_IMAGE_ALT}">',
            f"<title>{README_IMAGE_ALT}</title>",
            f"<style>{''.join(css)}</style>",
            *petals,
            *icons,
            f'<circle cx="{mid:g}" cy="{mid:g}" r="134" fill="#fff"'
            ' stroke="#dce6f0" stroke-width="2"/>',
            f'<text id="brand" x="{mid:g}" y="{mid + 15:g}" font-size="44"'
            f' fill="#155799">ReefTech</text>',
            *names,
            "</svg>",
            "",
        ]
    )
    target = out / "ecosystem-flower.svg"
    target.write_text(svg, encoding="utf-8")
    print("updated", target)


def main() -> int:
    root = Path(".")
    out = root / "reeftank" / ASSETS
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("skipped flower assets: Pillow is not installed")
        return 0
    missing = [r for r in PROJECTS if not (root / r / "icon.png").is_file()]
    if missing:
        print(f"skipped flower assets: no icon.png for {', '.join(missing)}")
        return 0
    out.mkdir(parents=True, exist_ok=True)
    thumbnails(root, out)
    readme_image(root, out)
    animated_svg(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
