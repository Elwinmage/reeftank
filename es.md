---
charset: utf-8
layout: default
title: ReefTech Project Ecosystem
theme: jekyll-theme-cayman
lang: es
---

{% include language-selector.html %}

# Mis herramientas ReefTank

Bienvenido a la documentación de mis proyectos para acuarios de arrecife.

<video src="assets/videos/logo_v1.mp4" 
       autoplay 
       loop 
       muted 
       playsinline 
       style="width:100%; border-radius: 8px;height: 390px;object-fit: cover;">
</video>

<!-- generated:flower:start -->

{% include ecosystem-flower.html %}

<nav class="eco-flower" aria-label="Proyectos ReefTech" data-open="Abrir el proyecto" data-hint="Once proyectos que encajan entre sí. Cada uno funciona también por su cuenta.">
  <div class="eco-center">
    <strong>ReefTech</strong>
    <span>Once proyectos que encajan entre sí. Cada uno funciona también por su cuenta.</span>
  </div>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-card" data-repo="ha-reef-card" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component ha-reeftank-component reefbeatEnergyBackup" style="--a:0deg;--x:50.00%;--y:14.00%;--c:#0f7f47">
    <img src="{{ '/assets/flower/ha-reef-card.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Reef Card</span>
    <span class="eco-text"><strong>ha-reef-card</strong><span>La tarjeta Lovelace de todo el ecosistema de arrecife, y la única forma de editar los programas avanzados.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reefbeat-component" data-repo="ha-reefbeat-component" data-links="ha-reef-blueprints reefbeatEnergyBackup ha-reef-card reef-colorimeter" style="--a:32.7273deg;--x:69.46%;--y:19.71%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reefbeat-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefBeat</span>
    <span class="eco-text"><strong>ha-reefbeat-component</strong><span>Los aparatos Red Sea ReefBeat en Home Assistant, en local y sin nube.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-aquamedic-component" data-repo="ha-aquamedic-component" data-links="ha-reef-blueprints ha-reef-card reef-colorimeter" style="--a:65.4545deg;--x:82.75%;--y:35.05%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-aquamedic-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Aqua Medic</span>
    <span class="eco-text"><strong>ha-aquamedic-component</strong><span>Bombas de movimiento, de retorno, dosificadoras y skimmers Aqua Medic, mediante la API de Gizwits.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-vson-component" data-repo="ha-vson-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:98.1818deg;--x:85.63%;--y:55.12%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-vson-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">VSON</span>
    <span class="eco-text"><strong>ha-vson-component</strong><span>Comederos automáticos VSON, a través de la nube del fabricante o en local tras reflashearlos con ESPHome.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-maintenance-component" data-repo="ha-reef-maintenance-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:130.909deg;--x:77.21%;--y:73.57%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reef-maintenance-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Maintenance</span>
    <span class="eco-text"><strong>ha-reef-maintenance-component</strong><span>Limpieza y desgaste de los equipos con los que Home Assistant no sabe hablar.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-colorimeter" data-repo="reef-colorimeter" data-links="ha-reeftank-component ha-reefbeat-component ha-aquamedic-component" style="--a:163.636deg;--x:60.14%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-colorimeter.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Colorimeter</span>
    <span class="eco-text"><strong>reef-colorimeter</strong><span>Lee los test de agua colorimétricos en lugar del ojo, en una cámara impresa en 3D, y trae la nueva dosis que proponen las bombas dosificadoras. En desarrollo.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-co2-scrubber" data-repo="reef-co2-scrubber" data-links="" style="--a:196.364deg;--x:39.86%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-co2-scrubber.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">CO₂ Scrubber</span>
    <span class="eco-text"><strong>reef-co2-scrubber</strong><span>Sube el pH retirando el CO₂ del aire del skimmer, con seguimiento en Home Assistant. En desarrollo.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-blueprints" data-repo="ha-reef-blueprints" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component" style="--a:229.091deg;--x:22.79%;--y:73.57%;--c:#a86a00">
    <img src="{{ '/assets/flower/ha-reef-blueprints.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Blueprints</span>
    <span class="eco-text"><strong>ha-reef-blueprints</strong><span>Automatizaciones compartidas: mantenimiento atrasado, aparato inaccesible, prueba del calentador.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reefbeatEnergyBackup" data-repo="reefbeatEnergyBackup" data-links="ha-reef-card ha-reefbeat-component" style="--a:261.818deg;--x:14.37%;--y:55.12%;--c:#a86a00">
    <img src="{{ '/assets/flower/reefbeatEnergyBackup.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Energy Backup</span>
    <span class="eco-text"><strong>reefbeatEnergyBackup</strong><span>Servicio en Raspberry Pi que mantiene el equipo vital del acuario durante un corte de luz.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reeftank-catalog" data-repo="reeftank-catalog" data-links="ha-reeftank-component" style="--a:294.545deg;--x:17.25%;--y:35.05%;--c:#c8431f">
    <img src="{{ '/assets/flower/reeftank-catalog.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Catalog</span>
    <span class="eco-text"><strong>reeftank-catalog</strong><span>Las fichas de peces, invertebrados y plantas que usa la vista del acuario.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reeftank-component" data-repo="ha-reeftank-component" data-links="reeftank-catalog ha-reef-card reef-colorimeter" style="--a:327.273deg;--x:30.54%;--y:19.71%;--c:#c8431f">
    <img src="{{ '/assets/flower/ha-reeftank-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefTank</span>
    <span class="eco-text"><strong>ha-reeftank-component</strong><span>El propio acuario: escenas, seres vivos y seguimiento de los parámetros del agua.</span></span>
  </a>
</nav>

<!-- generated:flower:end -->

{% include toc-generator.html %}

* Table of Contents / Sommaire
{:toc}


---

## <img width="38" height="37" alt="image" src="https://images.icon-icons.com/2107/PNG/512/file_type_homeassistant_icon_130543.png" /> Integraciones y tarjetas Home Assistant

---

> Desde Home Assistant 2026.11, HACS forma parte de Home Assistant con el nombre de **Marketplace** (*Ajustes > Marketplace*). En un Home Assistant más antiguo, los mismos pasos funcionan en HACS.

### Integraciones

#### 🐠 [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component)

**Integración local para el ecosistema Red Sea ReefBeat.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Gestiona tus dispositivos Red Sea ReefBeat **localmente** (sin cloud): ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun y ReefWave.

> ⚠️ Este no es un repositorio oficial de Red Sea. Uso bajo tu propia responsabilidad.

**Funciones principales:**
- **Control 100% local** — sin dependencia del cloud para la mayoría de dispositivos
- Detección automática de dispositivos en la red local (con modo manual y soporte de subredes)
- Iconos personalizados para todos los dispositivos ReefBeat
- Notificaciones de actualización de firmware (con Cloud API opcional)
- Modo de actualización en tiempo real de la configuración
- **Regulación de dosificación** para la ReefDose: dosificación asistida a partir de sus resultados de test, salmuera regulada según la salinidad
- **Modo Poseidon** (experimental): un relé local que sustituye la mayor parte de las consultas por lo que envían los dispositivos, con el historial de dosis y las alarmas de los dispositivos como eventos de Home Assistant
- Soporte multilingüe

<!-- generated:beat-devices:start -->

**Dispositivos soportados:**

> ✅ Soportado &nbsp;|&nbsp; 🚧 En curso &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no soportado

| Dispositivo | Modelos | Estado |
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

**Particularidades de ReefWave:** ReefWave es el único dispositivo vinculado al cloud de ReefBeat. Tres modos de operación están disponibles — Cloud, Local e Híbrido — para que elijas el equilibrio entre control local total y sincronización con la app móvil ReefBeat.

**Instalación:** Disponible directamente en el [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reefbeat-component&category=integration) — busca "redsea" o "reefbeat".

---

#### 🌊 [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component)

**Control de bombas Aqua Medic vía Home Assistant mediante la API cloud Gizwits.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Controla tus bombas Aqua Medic desde Home Assistant vía la API cloud Gizwits (mismo backend que la app oficial de Aqua Medic).

<!-- generated:aqua-devices:start -->

**Dispositivos soportados:**

> ✅ Soportado &nbsp;|&nbsp; 🚧 En curso &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no soportado

| Dispositivo | Estado |
|------|------|
| **EcoDrift / SmartDrift x.1 / x.3** (de movimiento) | ✅ |
| **DC Runner x.1 / x.2 / x.3** (bomba de retorno) | ✅ |
| **DC Runner** (bomba de skimmer) | ✅ |
| **Reefdoser EVO 3 / EVO 5** (bomba dosificadora) | ✅ |
| **Reefdoser EVO 1** (bomba dosificadora) | 🧪 |

<!-- generated:aqua-devices:end -->

**Funciones EcoDrift / SmartDrift:**
- Encendido/apagado, tipo de onda (Pulso/Marea), modo alimentación, temporizador, modo control 0-10V
- Modos de onda: Clásico, Sinusoidal, Aleatorio, Flujo constante
- Enlace: Independiente, Maestro, Esclavo
- Control de caudal, frecuencia y duración de alimentación
- Programa por franjas, hasta 48 franjas
- Sensores de diagnóstico completos (sobrecorriente, sobretensión, sobretemperatura, rotor bloqueado, marcha en seco, UART)

**Funciones DC Runner:**
- Encendido/apagado, modo alimentación (pausa 1–60 min), modo control 0-10V
- Control de caudal (30–100%)
- Programa por franjas, hasta 48 franjas
- Sensores de fallo de diagnóstico (marcha en seco, rotor bloqueado, tensión, sobrecorriente, sobretemperatura, UART)

**Funciones Reefdoser EVO 1 / EVO 3 / EVO 5:**
- Encendido/apagado, dosificación manual por canal
- Programa de dosis por canal (hasta 24 dosis al día), modo intervalo, activación del programa
- Calibración guiada, un canal cada vez
- Suplemento por canal desde el catálogo compartido, tamaño del envase y volumen restante, días restantes con alerta de stock bajo
- Dosis y volumen dispensados hoy
- Control en la red local (EVO 3 / EVO 5)

[![Ver el video](https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg)](https://www.youtube.com/watch?v=NVk8CmkF0Xc)

**Instalación:** Busque «Aqua Medic» en *Ajustes > Marketplace*.

---

<!-- generated:vson:start -->

#### 🐟 [ha-vson-component](https://github.com/Elwinmage/ha-vson-component)

Comederos automáticos VSON en Home Assistant a través de la API cloud VSON. El comedero WP8621 también puede funcionar **totalmente en local** reflasheándolo con [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — la misma placa, sin cloud.

**Dispositivos soportados:**

> ✅ Soportado &nbsp;|&nbsp; 🚧 En curso &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no soportado

| Dispositivo | Modelos | Estado |
|------|------|------|
| **WP8621 automatic fish feeder** | variants N/E/H/F/B/P/A/C | ✅ |
| **Any other VSON device** | detected | 🧪 |

<!-- generated:vson:end -->

---

<!-- generated:maintenance:start -->

#### 🐙 [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component)

**Seguimiento de mantenimiento para equipos que Home Assistant no alcanza.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Bombas de movimiento, bombas de retorno, skimmers, reactores — todo lo que limpia a mano. Una entrada por marca, un dispositivo por equipo, cuatro entidades por tarea: un botón que registra el trabajo, un número para el intervalo, un interruptor para silenciar los avisos y una fecha para retrodatar la última intervención.

**Funciones principales:**

- Preajustes para Tunze, Jebao y equipos genéricos, con los intervalos del fabricante cuando los publica
- Una biblioteca común de 22 tareas, traducida a 8 idiomas
- Retrodatación, para que un equipo nuevo no empiece en «nunca hecho»
- Servicio `reef_maintenance.reset` — pegue una etiqueta NFC en la bomba y escanéela al terminar
- Mismo contrato `reef_role` que las integraciones conectadas: las tareas aparecen en la vista de mantenimiento de la tarjeta

**Instalación:** Busque "reef-maintenance" en *Ajustes > Marketplace*.

<!-- generated:maintenance:end -->

---

<!-- generated:reeftank:start -->

#### 🐟 [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component)

**Una imagen viva de su acuario en el panel.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/doc/img/preview.webp" width="70%" alt="ReefTank"/></p>

La integración detrás de la tarjeta de acuario de ha-reef-card: su foto, el agua iluminada por sus lámparas reales, peces y corales animados, y sus dispositivos y entidades encima. Guarda los acuarios, sus imágenes y su fauna, y registra las alimentaciones.

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-freshwater-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-freshwater.mp4" type="video/mp4">
</video>
<figcaption><em>De una foto a un acuario de agua dulce</em></figcaption>
</figure>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-reef-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-reef.mp4" type="video/mp4">
</video>
<figcaption><em>De una foto a un arrecife de 2000 L</em></figcaption>
</figure>

**Funciones principales:**

- Contornee el agua, la arena y las rocas en su propia foto — o dibuje el acuario con texturas de roca y arena
- Peces en cardumen, en aguas abiertas, sobre la arena o asomando de su madriguera, que se esconden tras las rocas de noche
- Agua teñida por sus lámparas (ReefLED o cualquier luz), corales que se mecen con las bombas
- Alimentaciones registradas desde comederos, atajos o un servicio; número de peces y corales como sensores; pH y ORP vigilados frente al propio historial del acuario
- Especies del [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), actualizadas automáticamente
- Acuario marino, de agua dulce o salobre: el editor solo ofrece las especies que viven en su agua
- Pruebas de agua (KH, Ca, Mg, NO3, PO4…) registradas desde la tarjeta o con un servicio y guardadas como sensores, uno por parámetro
- Su acuario mostrado en directo en su sitio en la vista 3D de su casa, con [House View](https://github.com/Elwinmage/ha-house-view-component) ([vídeo](https://youtu.be/MyXz5AVbtJI))

**Instalación:** Busque "ReefTank" en *Ajustes > Marketplace*, e instale ha-reef-card para la tarjeta.

<!-- generated:reeftank:end -->

---

### Tarjetas

#### 🪸 [ha-reef-card](https://github.com/Elwinmage/ha-reef-card)

**Tarjeta Lovelace personalizada para paneles de arrecife.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Lit](https://img.shields.io/badge/Lit-3.3-blue?style=flat-square&logo=lit)](https://lit.dev/)

La **Reef Card** para Home Assistant te ayuda a gestionar tu acuario de arrecife directamente desde tu panel. Combinada con [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), detecta y soporta automáticamente tus dispositivos Red Sea (ReefBeat).

> Los dispositivos no-Redsea también pueden ser soportados — [solicítalo aquí](https://github.com/Elwinmage/ha-reef-card/discussions/2).

<!-- generated:card-devices:start -->

**Dispositivos soportados:**

> ✅ Soportado &nbsp;|&nbsp; 🚧 En curso &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no soportado

| Dispositivo | Estado | Puntos fuertes |
|------|------|------|
| **ReefDose (RSDOSE2/4)** | ✅ | Planificación completa, dosificación manual, cebado y calibración, gestión de suplementos, seguimiento de uso, regulación de dosificación (asistida, salmuera), historial de dosis |
| **ReefMat (RSMAT250/500/1200)** | ✅ | Estado del rollo animado, avance manual/automático/programado, estado del sensor, gráficos semanales y mensuales |
| **ReefRun (RSRUN)** | ✅ | Control de velocidad de bomba, editor de programas, gestión del sobreespumado |
| **ReefATO+** | ✅ | Nivel de agua, sonda de fugas, diagnóstico de bomba, gráfico de consumo, zumbador de fuga |
| **ReefControl (RSCONTROLPRO)** | ✅ | Sondas con barras de nivel, tendencias e historial de 7 días, calibración guiada pH/EC/ORP/temperatura, puertos 12V, ATO, zumbador, regleta emparejada |
| **ReefControl (RSCONTROLLITE)** | 🧪 | Sondas con barras de nivel, tendencias e historial de 7 días, calibración guiada pH/EC/ORP/temperatura, puertos 12V, ATO, zumbador, regleta emparejada |
| **ReefControl-Power (RSPOWER6)** | ✅ | Control por toma, modos encendido/apagado/programa/sonda, dispositivos vinculados, sonda de temperatura local o enlace ReefControl |
| **ReefControl-Power (RSPOWER8)** | 🧪 | Control por toma, modos encendido/apagado/programa/sonda, dispositivos vinculados, sonda de temperatura local o enlace ReefControl |
| **ReefLed (G1)** | ✅ | Cielo con sol y luna, haz con el programa del día, deslizadores intensidad/color o blanco/azul, editor de programas (kelvin o blanco/azul, nubes), modo meteorológico, grupos con amanecer escalonado, aclimatación |
| **ReefLed (G2)** | 🧪 | Cielo con sol y luna, haz con el programa del día, deslizadores intensidad/color o blanco/azul, editor de programas (kelvin o blanco/azul, nubes), modo meteorológico, grupos con amanecer escalonado, aclimatación |
| **ReefWave (RSWAVE25/45)** | ✅ | Vista animada de la bomba, velocidad y dirección, biblioteca de olas, editor de programa por franjas, grupos de bombas |
| **Aqua Medic EcoDrift / SmartDrift** | ✅ | Velocidad de la bomba en la imagen, fallos, pausa de alimentación, editor de programa por franjas |
| **Aqua Medic DC Runner (return, skimmer)** | ✅ | Vista de bomba de retorno o de skimmer según el rol de la integración, velocidad, fallos, editor de programa por franjas |
| **Aqua Medic Reefdoser EVO 3 / EVO 5** | ✅ | La misma vista que la ReefDose: botella de suplemento y tubo de color por canal, nivel y días restantes, progreso de la dosis diaria, dosificación manual, editor del programa de dosis, calibración, cola de próximas dosis |
| **Aqua Medic Reefdoser EVO 1** | 🧪 | La misma vista que la ReefDose: botella de suplemento y tubo de color por canal, nivel y días restantes, progreso de la dosis diaria, dosificación manual, editor del programa de dosis, calibración, cola de próximas dosis |
| **Chihiros dosing pumps (2 / 4 heads)** | ✅ | La misma vista que la Reefdoser EVO, por Bluetooth mediante una integración chihiros y ha-reeftank-component: suplemento, editor de programa, dosificación asistida, tareas de mantenimiento |
| **Seneye Reef / Home / Pond** | ✅ | Anillos o indicadores de temperatura, pH, NH3, O2 y luz, tendencias, rangos de los parámetros del agua, alimenta las medidas del acuario |
| **Energy Backup (reefbeatEnergyBackup)** | ✅ | Flujos de energía de la red, la batería y las bombas, dibujados con Power Flow Card Plus |
| **VSON fish feeder (hacked, ESPHome)** | ✅ | Imagen viva del comedero, franjas de alimentación, aviso de reserva, alimentar ahora |
| **Aquarium view (ha-reeftank-component)** | ✅ | La foto de su acuario con dispositivos y entidades en vivo, agua teñida por sus lámparas, peces y corales animados, editor de escena de siete pestañas |

<!-- generated:card-devices:end -->

**Destacados ReefDose:**
- Tarjeta de 6 zonas: config/WiFi, estados, dosificación manual con atajos, planificación por cabezal con progreso circular, gestión de suplementos con imágenes de marcas, y cola de próximas dosis
- Soporte de flujos de cebado y calibración
- Diálogos de regulación de dosificación: dosificación asistida, salmuera con su gráfico de salinidad
- Biblioteca de suplementos con imágenes para Red Sea, Tropic Marin, Quantum, ATI, Aqua Forest y más

**Destacados ReefMat:**
- Tarjeta de 7 zonas con fondo animado que cambia según el uso del rollo (0%–100%)
- Info en tiempo real del rollo: longitud restante, media diaria, días restantes estimados
- Controles de avance manual, automático y programado
- Visualización del estado del sensor de nivel (conectado, desconectado, sucio)
- Gráficos de consumo semanal y mensal

**Vista de acuario:** una segunda tarjeta, `custom:reef-aquarium-card`, muestra una imagen viva de su acuario. Necesita [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component).

**Instalación:** Disponible directamente en el [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reef-card&category=plugin) — busca "reef-card".

**Configuración:** Sin el parámetro `device`, la tarjeta detecta automáticamente todos los dispositivos ReefBeat y te permite elegir. Establece el parámetro `device` para forzar un dispositivo específico.

<!-- generated:card-videos:start -->

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=Qee5LH0T9wQ"><img src="https://img.youtube.com/vi/Qee5LH0T9wQ/0.jpg" alt="Demo ReefDose" width="300"/></a><br/><em>Demo ReefDose</em></td>
<td><a href="https://www.youtube.com/watch?v=yyNyUSitb1E"><img src="https://img.youtube.com/vi/yyNyUSitb1E/0.jpg" alt="Demo ReefMat" width="300"/></a><br/><em>Demo ReefMat</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=Xxv38OPqiGI"><img src="https://img.youtube.com/vi/Xxv38OPqiGI/0.jpg" alt="Demo ReefRun" width="300"/></a><br/><em>Demo ReefRun</em></td>
<td><a href="https://www.youtube.com/watch?v=Ko46fHonOP4"><img src="https://img.youtube.com/vi/Ko46fHonOP4/0.jpg" alt="Demo Mantenimiento" width="300"/></a><br/><em>Demo Mantenimiento</em></td>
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
<td><a href="https://www.youtube.com/watch?v=ZtYobmQZf9k"><img src="https://img.youtube.com/vi/ZtYobmQZf9k/0.jpg" alt="Demo vista de acuario" width="300"/></a><br/><em>Demo vista de acuario</em></td>
<td><a href="https://www.youtube.com/watch?v=MyXz5AVbtJI"><img src="https://img.youtube.com/vi/MyXz5AVbtJI/0.jpg" alt="Demo House View (vista 3D de la casa)" width="300"/></a><br/><em>Demo House View (vista 3D de la casa)</em></td>
</tr>
</table>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/assisted-dosing-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/assisted-dosing.mp4" type="video/mp4">
</video>
<figcaption><em>Dosificación asistida: KH, yodo y reef-colorimeter en tres bombas dosificadoras</em></figcaption>
</figure>

<!-- generated:card-videos:end -->

---

## 🔌 Infraestructura

---

#### ⚡ [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup)

**Sistema autónomo de respaldo con batería para acuarios de arrecife Red Sea.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Mantén tus ReefWave, ReefRun y DC Skimmer funcionando durante cortes de luz con una batería LiFePO₄ 24V, una Raspberry Pi y degradación inteligente de bombas.

<img src="https://github.com/Elwinmage/reefbeatEnergyBackup/raw/main/docs/images/power-flow-card.png" />

**Funciones principales:**
- **Monitoreo de batería** vía INA226 (I2C) + cargador Victron BLE opcional
- **Detección instantánea** de cortes mediante relé 230V en GPIO
- **Degradación progresiva** de bombas — niveles SoC calculados desde una autonomía objetivo
- **Failover de red 3 niveles** — Ethernet → Wi-Fi → hotspot espejo autónomo
- **Failover 4G/LTE** — notificaciones y acceso cloud ReefBeat vía módem USB o tethering
- **Notificaciones push** vía [ntfy.sh](https://ntfy.sh) (gratis, sin cuenta)
- **Integración Home Assistant** — auto-discovery MQTT, entidad de actualización, blueprint de test
- **Watchdog del modo Poseidon** — vigila el relé MQTT de ha-reefbeat-component y devuelve los dispositivos al modo normal cuando cae
- **Auto-actualización** — verifica GitHub, botón "Instalar" en HA

**Niveles de hardware:**

| Nivel | Lo que obtienes | Presupuesto |
|-------|----------------|-------------|
| **1 — Básico** | Batería + cables, respaldo pasivo | ~290 € |
| **2 — Normal** *(recomendado)* | + RPi + INA226 + relé, monitoreo & automatización | ~402 € |
| **3 — Avanzado** | + Cargador Victron BLE, disyuntor conectado, módem 4G | ~664 € |

**Instalación:**
```bash
curl -sL https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/install.sh | sudo bash
```

> Funciona independientemente o como complemento de [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) para una gestión de arrecife completamente integrada.

---

<!-- generated:blueprints:start -->

#### 🐬 [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints)

**Blueprints de automatización para todo el ecosistema.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-blueprints/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Le avisa en el móvil de los mantenimientos vencidos, encontrados por el atributo común `reef_role` para cubrir todas las integraciones, y de los dispositivos que dejaron de responder. Prueba sus calentadores uno a uno y le avisa cuando un relé está apagado pero su aparato sigue consumiendo. Ocho idiomas, un botón de importación por idioma.

**Instalación:** importe desde el repositorio, un botón por idioma.

<!-- generated:blueprints:end -->

---

<!-- generated:colorimeter:start -->

#### 🧪 [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter)

**Lee sus tests de agua en lugar del ojo.**

🚧 **En desarrollo**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Una cámara impresa en 3D y una placa ESP32-S3 con cámara: el vial se lee bajo una luz siempre igual frente a la escala de colores de su kit, fotografiada una sola vez. Temporizadores de reacción, reconocimiento del test por su color, solo (pantalla y botones), desde su propia página o desde Home Assistant. Cada valor se registra en ha-reeftank-component y vuelve con su tendencia y la dosis que una ReefDose (redsea), una Reefdoser EVO (aquamedic) o una bomba Chihiros (reeftank) en dosificación asistida propone a partir de él: sí la ajusta en la bomba, no la deja pendiente.

**Instalación:** piezas impresas, y luego una imagen lista grabada desde el navegador (ESPHome); la guía, en ocho idiomas, está en el repositorio.

<!-- generated:colorimeter:end -->

---

<!-- generated:scrubber:start -->

#### 🫧 [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber)

**Sube el pH del acuario retirando el CO₂ del aire del skimmer.**

🚧 **En desarrollo**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)](https://github.com/Elwinmage/reef-co2-scrubber/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Un depurador de CO₂ con recirculación (cal sodada) impreso en 3D: el aire del vaso del skimmer vuelve a pasar por la cal sodada en lugar de salir a la habitación. Con su trampa de agua y su seguimiento en Home Assistant: desgaste de la cal sodada visto por una cámara, caudal de aire y nivel de la trampa, su propia tarjeta Lovelace y un blueprint para las tres alertas.

**Instalación:** piezas impresas (STL y STEP) y después el firmware (MQTT o ESPHome); la guía está en inglés y en francés.

<!-- generated:scrubber:end -->

---

## 📐 Modelos 3D

### ReefRun DC Skimmer
#### 📦 [*Herramienta para impulsor de skimmer DC Red Sea*](https://www.thingiverse.com/thing:7313258)


<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer id="aquarium-model"
                src="assets/models/redsea-key.glb"
                alt="Llave Red Sea 3D"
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

**Demostración en video:**
<video width="100%" height="auto" controls poster="assets/models/redsea-key.png" style="border-radius: 8px; margin: 20px 0; background: #000;">
  <source src="assets/videos/redsea_skimmer.webm" type="video/webm">
  Your browser does not support the video tag.
</video>


<!-- generated:skimmer-risers:start -->

#### 📦 [*Elevadores de patas para skimmer DC Red Sea*](https://www.thingiverse.com/thing:7420525)

Elevadores para las patas del skimmer DC Red Sea, para ajustar su altura en el sump. Cuatro versiones: 80, 70, 60 y 50 mm.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-skimmer-risers.glb"
                alt="Elevadores de patas para skimmer DC Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

### Tests del agua

#### 📦 [*Organizador para tests de acuario de arrecife Red Sea*](https://www.thingiverse.com/thing:7429899)

Un sistema de almacenamiento para los kits de test de agua de arrecife Red Sea.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-tests-organizer.glb"
                alt="Organizador para tests de acuario de arrecife Red Sea"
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

## 💬 Contacto y soporte

- **Preguntas y peticiones de funciones:** abra una discusión en el proyecto correspondiente — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues) · [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber/issues)
- **Informes de errores:** abra una issue en ese mismo proyecto, con los detalles.
- **Apoyar el proyecto:** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
