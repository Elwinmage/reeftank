---
charset: utf-8
layout: default
title: ReefTech Project Ecosystem
theme: jekyll-theme-cayman
lang: pl
---

{% include language-selector.html %}

# Moje narzędzia ReefTank

Witamy w dokumentacji moich projektów do akwariów rafowych.

<video src="assets/videos/logo_v1.mp4" 
       autoplay 
       loop 
       muted 
       playsinline 
       style="width:100%; border-radius: 8px;height: 390px;object-fit: cover;">
</video>

<!-- generated:flower:start -->

{% include ecosystem-flower.html %}

<nav class="eco-flower" aria-label="Projekty ReefTech" data-open="Otwórz projekt" data-hint="Jedenaście projektów, które się uzupełniają. Każdy działa też samodzielnie.">
  <div class="eco-center">
    <strong>ReefTech</strong>
    <span>Jedenaście projektów, które się uzupełniają. Każdy działa też samodzielnie.</span>
  </div>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-card" data-repo="ha-reef-card" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component ha-reeftank-component reefbeatEnergyBackup" style="--a:0deg;--x:50.00%;--y:14.00%;--c:#0f7f47">
    <img src="{{ '/assets/flower/ha-reef-card.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Reef Card</span>
    <span class="eco-text"><strong>ha-reef-card</strong><span>Karta Lovelace całego ekosystemu rafowego i jedyny sposób na edycję zaawansowanych programów.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reefbeat-component" data-repo="ha-reefbeat-component" data-links="ha-reef-blueprints reefbeatEnergyBackup ha-reef-card reef-colorimeter" style="--a:32.7273deg;--x:69.46%;--y:19.71%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reefbeat-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefBeat</span>
    <span class="eco-text"><strong>ha-reefbeat-component</strong><span>Urządzenia Red Sea ReefBeat w Home Assistant, lokalnie i bez chmury.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-aquamedic-component" data-repo="ha-aquamedic-component" data-links="ha-reef-blueprints ha-reef-card reef-colorimeter" style="--a:65.4545deg;--x:82.75%;--y:35.05%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-aquamedic-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Aqua Medic</span>
    <span class="eco-text"><strong>ha-aquamedic-component</strong><span>Pompy cyrkulacyjne, powrotne i dozujące oraz odpieniacze Aqua Medic, przez API Gizwits.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-vson-component" data-repo="ha-vson-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:98.1818deg;--x:85.63%;--y:55.12%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-vson-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">VSON</span>
    <span class="eco-text"><strong>ha-vson-component</strong><span>Karmniki VSON, przez chmurę producenta lub lokalnie po wgraniu ESPHome.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-maintenance-component" data-repo="ha-reef-maintenance-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:130.909deg;--x:77.21%;--y:73.57%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reef-maintenance-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Maintenance</span>
    <span class="eco-text"><strong>ha-reef-maintenance-component</strong><span>Czyszczenie i zużycie sprzętu, z którym Home Assistant nie potrafi rozmawiać.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-colorimeter" data-repo="reef-colorimeter" data-links="ha-reeftank-component ha-reefbeat-component ha-aquamedic-component" style="--a:163.636deg;--x:60.14%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-colorimeter.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Colorimeter</span>
    <span class="eco-text"><strong>reef-colorimeter</strong><span>Odczytuje kolorymetryczne testy wody zamiast oka, w komorze wydrukowanej w 3D, i podaje nową dawkę proponowaną przez pompy dozujące. W trakcie tworzenia.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-co2-scrubber" data-repo="reef-co2-scrubber" data-links="" style="--a:196.364deg;--x:39.86%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-co2-scrubber.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">CO₂ Scrubber</span>
    <span class="eco-text"><strong>reef-co2-scrubber</strong><span>Podnosi pH, usuwając CO₂ z powietrza odpieniacza, z nadzorem w Home Assistant. W trakcie tworzenia.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-blueprints" data-repo="ha-reef-blueprints" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component" style="--a:229.091deg;--x:22.79%;--y:73.57%;--c:#a86a00">
    <img src="{{ '/assets/flower/ha-reef-blueprints.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Blueprints</span>
    <span class="eco-text"><strong>ha-reef-blueprints</strong><span>Wspólne automatyzacje: zaległa konserwacja, nieosiągalne urządzenie, test grzałki.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reefbeatEnergyBackup" data-repo="reefbeatEnergyBackup" data-links="ha-reef-card ha-reefbeat-component" style="--a:261.818deg;--x:14.37%;--y:55.12%;--c:#a86a00">
    <img src="{{ '/assets/flower/reefbeatEnergyBackup.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Energy Backup</span>
    <span class="eco-text"><strong>reefbeatEnergyBackup</strong><span>Usługa na Raspberry Pi, która podtrzymuje kluczowy sprzęt akwarium podczas awarii zasilania.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reeftank-catalog" data-repo="reeftank-catalog" data-links="ha-reeftank-component" style="--a:294.545deg;--x:17.25%;--y:35.05%;--c:#c8431f">
    <img src="{{ '/assets/flower/reeftank-catalog.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Catalog</span>
    <span class="eco-text"><strong>reeftank-catalog</strong><span>Karty ryb, bezkręgowców i roślin używane przez widok akwarium.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reeftank-component" data-repo="ha-reeftank-component" data-links="reeftank-catalog ha-reef-card reef-colorimeter" style="--a:327.273deg;--x:30.54%;--y:19.71%;--c:#c8431f">
    <img src="{{ '/assets/flower/ha-reeftank-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefTank</span>
    <span class="eco-text"><strong>ha-reeftank-component</strong><span>Samo akwarium: sceny, obsada i śledzenie parametrów wody.</span></span>
  </a>
</nav>

<!-- generated:flower:end -->

{% include toc-generator.html %}

* Table of Contents / Sommaire
{:toc}


---

## <img width="38" height="37" alt="image" src="https://images.icon-icons.com/2107/PNG/512/file_type_homeassistant_icon_130543.png" /> Integracje i karty Home Assistant

---

> Od Home Assistant 2026.11 HACS jest częścią Home Assistant pod nazwą **Marketplace** (*Ustawienia > Marketplace*). W starszym Home Assistant te same kroki działają w HACS.

### Integracje

#### 🐠 [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component)

**Lokalna integracja dla ekosystemu Red Sea ReefBeat.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Zarządzaj urządzeniami Red Sea ReefBeat **lokalnie** (bez chmury): ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun i ReefWave.

> ⚠️ To nie jest oficjalne repozytorium Red Sea. Używasz na własne ryzyko.

**Główne funkcje:**
- **100% lokalna kontrola** — brak zależności od chmury dla większości urządzeń
- Automatyczne wykrywanie urządzeń w sieci lokalnej (z trybem ręcznym i obsługą podsieci)
- Niestandardowe ikony dla wszystkich urządzeń ReefBeat
- Powiadomienia o aktualizacji firmware (z opcjonalnym Cloud API)
- Tryb aktualizacji konfiguracji w czasie rzeczywistym
- **Regulacja dozowania** dla ReefDose: dozowanie wspomagane na podstawie wyników testów, solanka regulowana według zasolenia
- **Tryb Poseidon** (eksperymentalny): lokalny przekaźnik, który zastępuje większość odpytywania tym, co wysyłają urządzenia, z historią dawek i alarmami urządzeń jako zdarzeniami Home Assistant
- Obsługa wielu języków

<!-- generated:beat-devices:start -->

**Obsługiwane urządzenia:**

> ✅ Wspierane &nbsp;|&nbsp; 🚧 W trakcie &nbsp;|&nbsp; 🧪 Nieprzetestowane (może działać) &nbsp;|&nbsp; ❌ Jeszcze niewspierane

| Urządzenie | Modele | Status |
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

**Specyfika ReefWave:** ReefWave to jedyne urządzenie powiązane z chmurą ReefBeat. Dostępne są trzy tryby pracy — Cloud, Lokalny i Hybrydowy — abyś mógł wybrać równowagę między pełną kontrolą lokalną a synchronizacją z aplikacją mobilną ReefBeat.

**Instalacja:** Dostępne bezpośrednio w [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reefbeat-component&category=integration) — szukaj "redsea" lub "reefbeat".

---

#### 🌊 [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component)

**Sterowanie pompami Aqua Medic przez Home Assistant za pomocą API chmury Gizwits.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Steruj pompami Aqua Medic z Home Assistant za pomocą API chmury Gizwits (ten sam backend co oficjalna aplikacja Aqua Medic).

<!-- generated:aqua-devices:start -->

**Obsługiwane urządzenia:**

> ✅ Wspierane &nbsp;|&nbsp; 🚧 W trakcie &nbsp;|&nbsp; 🧪 Nieprzetestowane (może działać) &nbsp;|&nbsp; ❌ Jeszcze niewspierane

| Urządzenie | Status |
|------|------|
| **EcoDrift / SmartDrift x.1 / x.3** (cyrkulacyjna) | ✅ |
| **DC Runner x.1 / x.2 / x.3** (pompa obiegowa) | ✅ |
| **DC Runner** (pompa odpieniacza) | ✅ |
| **Reefdoser EVO 3 / EVO 5** (pompa dozująca) | ✅ |
| **Reefdoser EVO 1** (pompa dozująca) | 🧪 |

<!-- generated:aqua-devices:end -->

**Funkcje EcoDrift / SmartDrift:**
- Włączanie/wyłączanie, typ fali (Puls/Przypływ), tryb karmienia, timer, tryb sterowania 0-10V
- Tryby fal: Klasyczna, Sinusoidalna, Losowa, Stały przepływ
- Powiązanie: Niezależne, Master, Slave
- Sterowanie przepływem, częstotliwością i czasem karmienia
- Program przedziałów czasowych, do 48 przedziałów
- Kompletne czujniki diagnostyczne (nadprąd, przepięcie, przegrzanie, zablokowany wirnik, praca na sucho, UART)

**Funkcje DC Runner:**
- Włączanie/wyłączanie, tryb karmienia (pauza 1–60 min), tryb sterowania 0-10V
- Sterowanie przepływem (30–100%)
- Program przedziałów czasowych, do 48 przedziałów
- Diagnostyczne czujniki usterek (praca na sucho, zablokowany wirnik, napięcie, przetężenie, przegrzanie, UART)

**Funkcje Reefdoser EVO 1 / EVO 3 / EVO 5:**
- Włączanie/wyłączanie, ręczne dozowanie na kanał
- Program dawek na kanał (do 24 dawek dziennie), tryb interwałowy, włączanie programu
- Prowadzona kalibracja, jeden kanał na raz
- Suplement na kanał ze wspólnego katalogu, rozmiar pojemnika i pozostała objętość, pozostałe dni z alertem niskiego zapasu
- Dawki i objętość podane dzisiaj
- Sterowanie w sieci lokalnej (EVO 3 / EVO 5)

[![Obejrzyj wideo](https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg)](https://www.youtube.com/watch?v=NVk8CmkF0Xc)

**Instalacja:** Wyszukaj „Aqua Medic” w *Ustawienia > Marketplace*.

---

<!-- generated:vson:start -->

#### 🐟 [ha-vson-component](https://github.com/Elwinmage/ha-vson-component)

Automatyczne karmniki VSON w Home Assistant przez chmurowe API VSON. Karmnik WP8621 może też działać **w pełni lokalnie** po przeflashowaniu go na [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — ta sama płytka, bez chmury.

**Obsługiwane urządzenia:**

> ✅ Wspierane &nbsp;|&nbsp; 🚧 W trakcie &nbsp;|&nbsp; 🧪 Nieprzetestowane (może działać) &nbsp;|&nbsp; ❌ Jeszcze niewspierane

| Urządzenie | Modele | Status |
|------|------|------|
| **WP8621 automatic fish feeder** | variants N/E/H/F/B/P/A/C | ✅ |
| **Any other VSON device** | detected | 🧪 |

<!-- generated:vson:end -->

---

<!-- generated:maintenance:start -->

#### 🐙 [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component)

**Śledzenie konserwacji sprzętu, do którego Home Assistant nie ma dostępu.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Pompy cyrkulacyjne, pompy obiegowe, odpieniacze, reaktory — wszystko, co czyścisz ręcznie. Jeden wpis na markę, jedno urządzenie na sprzęt, cztery encje na zadanie: przycisk rejestrujący wykonanie, liczba dla interwału, przełącznik wyciszający powiadomienia i data do wstecznego wpisania ostatniej obsługi.

**Główne funkcje:**

- Ustawienia wstępne dla Tunze, Jebao i sprzętu generycznego, z interwałami producenta tam, gdzie są publikowane
- Wspólna biblioteka 22 zadań, przetłumaczona na 8 języków
- Wsteczne datowanie, aby nowy sprzęt nie zaczynał od „nigdy nie wykonano"
- Usługa `reef_maintenance.reset` — przyklej tag NFC na pompie i zeskanuj go po zakończeniu
- Ten sam kontrakt `reef_role` co integracje podłączone: zadania trafiają do widoku konserwacji karty

**Instalacja:** Wyszukaj "reef-maintenance" w *Ustawienia > Marketplace*.

<!-- generated:maintenance:end -->

---

<!-- generated:reeftank:start -->

#### 🐟 [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component)

**Żywy obraz Twojego akwarium na pulpicie.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/doc/img/preview.webp" width="70%" alt="ReefTank"/></p>

Integracja stojąca za kartą akwarium z ha-reef-card: Twoje zdjęcie, woda oświetlona prawdziwymi lampami, animowane ryby i koralowce oraz Twoje urządzenia i encje. Przechowuje akwaria, ich zdjęcia i obsadę oraz rejestruje karmienia.

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-freshwater-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-freshwater.mp4" type="video/mp4">
</video>
<figcaption><em>Od zdjęcia do akwarium słodkowodnego</em></figcaption>
</figure>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-reef-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-reef.mp4" type="video/mp4">
</video>
<figcaption><em>Od zdjęcia do rafy 2000 L</em></figcaption>
</figure>

**Główne funkcje:**

- Obrysuj wodę, piasek i skały na własnym zdjęciu — lub narysuj zbiornik z teksturami skał i piasku
- Ryby w ławicy, w otwartej wodzie, na piasku lub wyglądające z norki, nocą chowające się za skałami
- Woda zabarwiona przez Twoje lampy (ReefLED lub dowolne światło), koralowce falujące z pompami
- Karmienia z karmników, skrótów lub usługi; liczba ryb i koralowców jako sensory; pH i ORP porównywane z własną historią akwarium
- Gatunki z [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), aktualizowane automatycznie
- Akwarium morskie, słodkowodne lub słonawe: edytor proponuje tylko gatunki żyjące w Twojej wodzie
- Testy wody (KH, Ca, Mg, NO3, PO4…) zapisywane z karty lub przez usługę i przechowywane jako czujniki, po jednym na parametr
- Twoje akwarium pokazane na żywo na swoim miejscu w widoku 3D Twojego domu, z [House View](https://github.com/Elwinmage/ha-house-view-component) ([film](https://youtu.be/MyXz5AVbtJI))

**Instalacja:** Wyszukaj "ReefTank" w *Ustawienia > Marketplace* i zainstaluj ha-reef-card dla karty.

<!-- generated:reeftank:end -->

---

### Karty

#### 🪸 [ha-reef-card](https://github.com/Elwinmage/ha-reef-card)

**Niestandardowa karta Lovelace dla paneli rafowych.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Lit](https://img.shields.io/badge/Lit-3.3-blue?style=flat-square&logo=lit)](https://lit.dev/)

**Reef Card** dla Home Assistant pomaga zarządzać akwarium rafowym bezpośrednio z panelu. W połączeniu z [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) automatycznie wykrywa i obsługuje urządzenia Red Sea (ReefBeat).

> Urządzenia innych producentów mogą być również obsługiwane — [zgłoś zapotrzebowanie tutaj](https://github.com/Elwinmage/ha-reef-card/discussions/2).

<!-- generated:card-devices:start -->

**Obsługiwane urządzenia:**

> ✅ Wspierane &nbsp;|&nbsp; 🚧 W trakcie &nbsp;|&nbsp; 🧪 Nieprzetestowane (może działać) &nbsp;|&nbsp; ❌ Jeszcze niewspierane

| Urządzenie | Status | Najważniejsze |
|------|------|------|
| **ReefDose (RSDOSE2/4)** | ✅ | Pełne harmonogramowanie, dozowanie ręczne, zalewanie i kalibracja, zarządzanie suplementami, śledzenie zużycia, regulacja dozowania (wspomagana, solanka), historia dawek |
| **ReefMat (RSMAT250/500/1200)** | ✅ | Animowany stan rolki, przesuw ręczny/automatyczny/zaplanowany, stan czujnika, wykresy tygodniowe i miesięczne |
| **ReefRun (RSRUN)** | ✅ | Sterowanie prędkością pompy, edytor harmonogramów, zarządzanie nadmiernym odpienianiem |
| **ReefATO+** | ✅ | Poziom wody, sonda wycieku, diagnostyka pompy, wykres zużycia, buzzer wycieku |
| **ReefControl (RSCONTROLPRO)** | ✅ | Sondy z paskami poziomu, trendami i historią 7 dni, prowadzona kalibracja pH/EC/ORP/temperatury, porty 12V, ATO, buzzer, sparowana listwa zasilająca |
| **ReefControl (RSCONTROLLITE)** | 🧪 | Sondy z paskami poziomu, trendami i historią 7 dni, prowadzona kalibracja pH/EC/ORP/temperatury, porty 12V, ATO, buzzer, sparowana listwa zasilająca |
| **ReefControl-Power (RSPOWER6)** | ✅ | Sterowanie per gniazdo, tryby wł./wył./harmonogram/sonda, powiązane urządzenia, lokalna sonda temperatury lub połączenie z ReefControl |
| **ReefControl-Power (RSPOWER8)** | 🧪 | Sterowanie per gniazdo, tryby wł./wył./harmonogram/sonda, powiązane urządzenia, lokalna sonda temperatury lub połączenie z ReefControl |
| **ReefLed (G1)** | ✅ | Niebo ze słońcem i księżycem, wiązka z programem dnia, suwaki intensywność/kolor lub biały/niebieski, edytor programów (kelwiny lub biały/niebieski, chmury), tryb pogodowy, grupy z przesuniętym wschodem, aklimatyzacja |
| **ReefLed (G2)** | 🧪 | Niebo ze słońcem i księżycem, wiązka z programem dnia, suwaki intensywność/kolor lub biały/niebieski, edytor programów (kelwiny lub biały/niebieski, chmury), tryb pogodowy, grupy z przesuniętym wschodem, aklimatyzacja |
| **ReefWave (RSWAVE25/45)** | ✅ | Animowany widok pompy, prędkość i kierunek, biblioteka fal, edytor harmonogramu w przedziałach czasu, grupy pomp |
| **Aqua Medic EcoDrift / SmartDrift** | ✅ | Prędkość pompy na obrazie, usterki, pauza karmienia, edytor programu w przedziałach czasu |
| **Aqua Medic DC Runner (return, skimmer)** | ✅ | Widok pompy powrotnej lub odpieniacza zgodnie z rolą w integracji, prędkość, usterki, edytor programu w przedziałach czasu |
| **Aqua Medic Reefdoser EVO 3 / EVO 5** | ✅ | Ten sam widok co ReefDose: butelka suplementu i kolorowy wężyk na kanał, poziom i pozostałe dni, postęp dawki dziennej, dozowanie ręczne, edytor programu dawek, kalibracja, kolejka następnych dawek |
| **Aqua Medic Reefdoser EVO 1** | 🧪 | Ten sam widok co ReefDose: butelka suplementu i kolorowy wężyk na kanał, poziom i pozostałe dni, postęp dawki dziennej, dozowanie ręczne, edytor programu dawek, kalibracja, kolejka następnych dawek |
| **Chihiros dosing pumps (2 / 4 heads)** | ✅ | Ten sam widok co Reefdoser EVO, przez Bluetooth za pośrednictwem integracji chihiros i ha-reeftank-component: suplement, edytor programu, dozowanie wspomagane, zadania konserwacyjne |
| **Seneye Reef / Home / Pond** | ✅ | Pierścienie lub wskaźniki temperatury, pH, NH3, O2 i światła, trendy, zakresy parametrów wody, zasila pomiary akwarium |
| **Energy Backup (reefbeatEnergyBackup)** | ✅ | Przepływy energii sieci, baterii i pomp, rysowane przez Power Flow Card Plus |
| **VSON fish feeder (hacked, ESPHome)** | ✅ | Żywy obraz karmnika, sloty karmienia, ostrzeżenie o zapasie, nakarm teraz |
| **Aquarium view (ha-reeftank-component)** | ✅ | Zdjęcie akwarium z urządzeniami i encjami na żywo, woda zabarwiona przez Twoje lampy, animowane ryby i koralowce, edytor sceny z siedmioma zakładkami |

<!-- generated:card-devices:end -->

**Najważniejsze ReefDose:**
- Karta 6-strefowa: config/WiFi, stany, ręczne dozowanie ze skrótami, planowanie na głowicę z kołowym postępem, zarządzanie suplementami z obrazami marek, kolejka nadchodzących dawek
- Obsługa procesów zalewania i kalibracji
- Okna regulacji dozowania: dozowanie wspomagane, solanka z wykresem zasolenia
- Biblioteka suplementów z obrazami dla Red Sea, Tropic Marin, Quantum, ATI, Aqua Forest i innych

**Najważniejsze ReefMat:**
- Karta 7-strefowa z animowanym tłem zmieniającym się w zależności od zużycia rolki (0%–100%)
- Informacje o rolce w czasie rzeczywistym: pozostała długość, średnia dzienna, szacowane pozostałe dni
- Sterowanie posuwem ręcznym, automatycznym i zaplanowanym
- Wyświetlanie stanu czujnika poziomu (podłączony, odłączony, zabrudzony)
- Wykresy zużycia tygodniowego i miesięcznego

**Widok akwarium:** druga karta, `custom:reef-aquarium-card`, pokazuje żywy obraz Twojego akwarium. Wymaga [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component).

**Instalacja:** Dostępne bezpośrednio w [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reef-card&category=plugin) — szukaj "reef-card".

**Konfiguracja:** Bez parametru `device` karta automatycznie wykrywa wszystkie urządzenia ReefBeat i pozwala wybrać. Ustaw parametr `device`, aby wymusić konkretne urządzenie.

<!-- generated:card-videos:start -->

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=Qee5LH0T9wQ"><img src="https://img.youtube.com/vi/Qee5LH0T9wQ/0.jpg" alt="Demo ReefDose" width="300"/></a><br/><em>Demo ReefDose</em></td>
<td><a href="https://www.youtube.com/watch?v=yyNyUSitb1E"><img src="https://img.youtube.com/vi/yyNyUSitb1E/0.jpg" alt="Demo ReefMat" width="300"/></a><br/><em>Demo ReefMat</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=Xxv38OPqiGI"><img src="https://img.youtube.com/vi/Xxv38OPqiGI/0.jpg" alt="Demo ReefRun" width="300"/></a><br/><em>Demo ReefRun</em></td>
<td><a href="https://www.youtube.com/watch?v=Ko46fHonOP4"><img src="https://img.youtube.com/vi/Ko46fHonOP4/0.jpg" alt="Demo Konserwacja" width="300"/></a><br/><em>Demo Konserwacja</em></td>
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
<td><a href="https://www.youtube.com/watch?v=ZtYobmQZf9k"><img src="https://img.youtube.com/vi/ZtYobmQZf9k/0.jpg" alt="Demo widoku akwarium" width="300"/></a><br/><em>Demo widoku akwarium</em></td>
<td><a href="https://www.youtube.com/watch?v=MyXz5AVbtJI"><img src="https://img.youtube.com/vi/MyXz5AVbtJI/0.jpg" alt="Demo House View (widok 3D domu)" width="300"/></a><br/><em>Demo House View (widok 3D domu)</em></td>
</tr>
</table>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/assisted-dosing-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/assisted-dosing.mp4" type="video/mp4">
</video>
<figcaption><em>Dozowanie wspomagane: KH, jod i reef-colorimeter na trzech pompach dozujących</em></figcaption>
</figure>

<!-- generated:card-videos:end -->

---

## 🔌 Infrastruktura

---

#### ⚡ [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup)

**Autonomiczny system zasilania bateryjnego dla akwariów rafowych Red Sea.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Utrzymuj ReefWave, ReefRun i DC Skimmer w ruchu podczas przerw w zasilaniu dzięki baterii LiFePO₄ 24V, Raspberry Pi i inteligentnej redukcji pomp.

<img src="https://github.com/Elwinmage/reefbeatEnergyBackup/raw/main/docs/images/power-flow-card.png" />

**Główne funkcje:**
- **Monitorowanie baterii** przez INA226 (I2C) + opcjonalna ładowarka Victron BLE
- **Natychmiastowe wykrywanie** przerw w zasilaniu przez przekaźnik 230V na GPIO
- **Progresywna redukcja** pomp — poziomy SoC obliczone z docelowej autonomii
- **3-poziomowy failover sieci** — Ethernet → Wi-Fi → autonomiczny hotspot lustrzany
- **Failover 4G/LTE** — powiadomienia i dostęp do chmury ReefBeat przez modem USB lub tethering
- **Powiadomienia push** przez [ntfy.sh](https://ntfy.sh) (darmowe, bez konta)
- **Integracja Home Assistant** — MQTT auto-discovery, encja aktualizacji, blueprint testu baterii
- **Watchdog trybu Poseidon** — nadzoruje przekaźnik MQTT ha-reefbeat-component i przełącza urządzenia do trybu normalnego, gdy ten przestaje działać
- **Auto-aktualizacja** — sprawdza GitHub, przycisk "Zainstaluj" w HA

**Poziomy sprzętowe:**

| Poziom | Co otrzymujesz | Budżet |
|--------|---------------|--------|
| **1 — Podstawowy** | Bateria + kable, pasywny backup | ~290 € |
| **2 — Normalny** *(zalecany)* | + RPi + INA226 + przekaźnik, monitoring & automatyzacja | ~402 € |
| **3 — Zaawansowany** | + Ładowarka Victron BLE, inteligentny wyłącznik, modem 4G | ~664 € |

**Instalacja:**
```bash
curl -sL https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/install.sh | sudo bash
```

> Działa samodzielnie lub jako uzupełnienie [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) dla w pełni zintegrowanego zarządzania akwarium.

---

<!-- generated:blueprints:start -->

#### 🐬 [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints)

**Blueprinty automatyzacji dla całego ekosystemu.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-blueprints/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Powiadamia na telefonie o zaległych konserwacjach, znajdowanych przez wspólny atrybut `reef_role`, dzięki czemu obejmuje wszystkie integracje, oraz o urządzeniach, które przestały odpowiadać. Testuje grzałki pojedynczo i ostrzega, gdy przekaźnik jest wyłączony, a urządzenie nadal pobiera prąd. Osiem języków, jeden przycisk importu na język.

**Instalacja:** import z repozytorium, jeden przycisk na język.

<!-- generated:blueprints:end -->

---

<!-- generated:colorimeter:start -->

#### 🧪 [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter)

**Odczytuje testy wody zamiast oka.**

🚧 **W trakcie tworzenia**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Komora wydrukowana w 3D i płytka ESP32-S3 z kamerą: fiolka jest odczytywana w zawsze tym samym świetle względem skali barw swojego zestawu, sfotografowanej raz. Liczniki czasu reakcji, rozpoznawanie testu po kolorze, samodzielnie (ekran i przyciski), z własnej strony albo z Home Assistant. Każda wartość jest zapisywana w ha-reeftank-component i wraca z trendem oraz dawką, którą proponuje z niej ReefDose (redsea), Reefdoser EVO (aquamedic) lub pompa Chihiros (reeftank) w dozowaniu wspomaganym: tak ustawia ją na pompie, nie zostawia ją do decyzji.

**Instalacja:** części drukowane, potem gotowy obraz wgrany z przeglądarki (ESPHome); instrukcja w ośmiu językach jest w repozytorium.

<!-- generated:colorimeter:end -->

---

<!-- generated:scrubber:start -->

#### 🫧 [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber)

**Podnosi pH akwarium, usuwając CO₂ z powietrza odpieniacza.**

🚧 **W trakcie tworzenia**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)](https://github.com/Elwinmage/reef-co2-scrubber/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Wydrukowany w 3D pochłaniacz CO₂ z recyrkulacją (wapno sodowane): powietrze z kubka odpieniacza wraca przez wapno sodowane, zamiast trafiać do pokoju. Z łapaczem wody i nadzorem w Home Assistant: zużycie wapna sodowanego widziane przez kamerę, przepływ powietrza i poziom łapacza, własna karta Lovelace i blueprint trzech alertów.

**Instalacja:** części drukowane (STL i STEP), potem firmware (MQTT lub ESPHome); instrukcja jest po angielsku i francusku.

<!-- generated:scrubber:end -->

---

## 📐 Modele 3D

### ReefRun DC Skimmer
#### 📦 [*Narzędzie do wirnika odpieniacza DC Red Sea*](https://www.thingiverse.com/thing:7313258)


<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer id="aquarium-model"
                src="assets/models/redsea-key.glb"
                alt="Klucz Red Sea 3D"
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

**Demonstracja wideo:**
<video width="100%" height="auto" controls poster="assets/models/redsea-key.png" style="border-radius: 8px; margin: 20px 0; background: #000;">
  <source src="assets/videos/redsea_skimmer.webm" type="video/webm">
  Your browser does not support the video tag.
</video>


<!-- generated:skimmer-risers:start -->

#### 📦 [*Podwyższenia nóżek odpieniacza DC Red Sea*](https://www.thingiverse.com/thing:7420525)

Podwyższenia nóżek odpieniacza DC Red Sea, do ustawienia jego wysokości w sumpie. Cztery wersje: 80, 70, 60 i 50 mm.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-skimmer-risers.glb"
                alt="Podwyższenia nóżek odpieniacza DC Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

### Testy wody

#### 📦 [*Organizer na testy Red Sea do akwarium rafowego*](https://www.thingiverse.com/thing:7429899)

System przechowywania zestawów testów wody rafowej Red Sea.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-tests-organizer.glb"
                alt="Organizer na testy Red Sea do akwarium rafowego"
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

## 💬 Kontakt i wsparcie

- **Pytania i propozycje funkcji:** otwórz dyskusję w odpowiednim projekcie — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues) · [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber/issues)
- **Zgłoszenia błędów:** otwórz issue w tym samym projekcie, ze szczegółami.
- **Wesprzyj projekt:** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
