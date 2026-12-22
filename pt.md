---
layout: default
title: ReefTech Project Ecosystem
theme: jekyll-theme-cayman
lang: pt
---

{% include language-selector.html %}

# Minhas ferramentas ReefTank

Bem-vindo à documentação dos meus projetos para aquários de recife.

<video src="assets/videos/logo_v1.mp4" 
       autoplay 
       loop 
       muted 
       playsinline 
       style="width:100%; border-radius: 8px;height: 390px;object-fit: cover;">
</video>

<!-- generated:flower:start -->

{% include ecosystem-flower.html %}

<nav class="eco-flower" aria-label="Projetos ReefTech" data-open="Abrir o projeto" data-hint="Onze projetos que se encaixam. Cada um funciona também sozinho.">
  <div class="eco-center">
    <strong>ReefTech</strong>
    <span>Onze projetos que se encaixam. Cada um funciona também sozinho.</span>
  </div>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-card" data-repo="ha-reef-card" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component ha-reeftank-component reefbeatEnergyBackup" style="--a:0deg;--x:50.00%;--y:14.00%;--c:#0f7f47">
    <img src="{{ '/assets/flower/ha-reef-card.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Reef Card</span>
    <span class="eco-text"><strong>ha-reef-card</strong><span>O cartão Lovelace de todo o ecossistema de recife, e a única forma de editar os programas avançados.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reefbeat-component" data-repo="ha-reefbeat-component" data-links="ha-reef-blueprints reefbeatEnergyBackup ha-reef-card reef-colorimeter" style="--a:32.7273deg;--x:69.46%;--y:19.71%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reefbeat-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefBeat</span>
    <span class="eco-text"><strong>ha-reefbeat-component</strong><span>Os aparelhos Red Sea ReefBeat no Home Assistant, em local e sem cloud.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-aquamedic-component" data-repo="ha-aquamedic-component" data-links="ha-reef-blueprints ha-reef-card reef-colorimeter" style="--a:65.4545deg;--x:82.75%;--y:35.05%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-aquamedic-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Aqua Medic</span>
    <span class="eco-text"><strong>ha-aquamedic-component</strong><span>Bombas de circulação, de retorno, doseadoras e escumadores Aqua Medic, através da API Gizwits.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-vson-component" data-repo="ha-vson-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:98.1818deg;--x:85.63%;--y:55.12%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-vson-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">VSON</span>
    <span class="eco-text"><strong>ha-vson-component</strong><span>Alimentadores automáticos VSON, pela cloud do fabricante ou em local depois de reprogramados com ESPHome.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-maintenance-component" data-repo="ha-reef-maintenance-component" data-links="ha-reef-blueprints ha-reef-card" style="--a:130.909deg;--x:77.21%;--y:73.57%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/ha-reef-maintenance-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Maintenance</span>
    <span class="eco-text"><strong>ha-reef-maintenance-component</strong><span>Limpeza e desgaste dos equipamentos com que o Home Assistant não sabe falar.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-colorimeter" data-repo="reef-colorimeter" data-links="ha-reeftank-component ha-reefbeat-component ha-aquamedic-component" style="--a:163.636deg;--x:60.14%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-colorimeter.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Colorimeter</span>
    <span class="eco-text"><strong>reef-colorimeter</strong><span>Lê os testes de água colorimétricos no lugar do olho, numa câmara impressa em 3D, e traz a nova dose proposta pelas bombas doseadoras. Em desenvolvimento.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reef-co2-scrubber" data-repo="reef-co2-scrubber" data-links="" style="--a:196.364deg;--x:39.86%;--y:84.54%;--c:#1e6bb8">
    <img src="{{ '/assets/flower/reef-co2-scrubber.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">CO₂ Scrubber</span>
    <span class="eco-text"><strong>reef-co2-scrubber</strong><span>Sobe o pH retirando o CO₂ do ar do escumador, com acompanhamento no Home Assistant. Em desenvolvimento.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reef-blueprints" data-repo="ha-reef-blueprints" data-links="ha-reefbeat-component ha-aquamedic-component ha-vson-component ha-reef-maintenance-component" style="--a:229.091deg;--x:22.79%;--y:73.57%;--c:#a86a00">
    <img src="{{ '/assets/flower/ha-reef-blueprints.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Blueprints</span>
    <span class="eco-text"><strong>ha-reef-blueprints</strong><span>Automatizações partilhadas: manutenção em atraso, aparelho inacessível, teste do aquecedor.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reefbeatEnergyBackup" data-repo="reefbeatEnergyBackup" data-links="ha-reef-card ha-reefbeat-component" style="--a:261.818deg;--x:14.37%;--y:55.12%;--c:#a86a00">
    <img src="{{ '/assets/flower/reefbeatEnergyBackup.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Energy Backup</span>
    <span class="eco-text"><strong>reefbeatEnergyBackup</strong><span>Serviço em Raspberry Pi que mantém o equipamento vital do aquário durante um corte de energia.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/reeftank-catalog" data-repo="reeftank-catalog" data-links="ha-reeftank-component" style="--a:294.545deg;--x:17.25%;--y:35.05%;--c:#c8431f">
    <img src="{{ '/assets/flower/reeftank-catalog.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">Catalog</span>
    <span class="eco-text"><strong>reeftank-catalog</strong><span>As fichas de peixes, invertebrados e plantas usadas pela vista do aquário.</span></span>
  </a>
  <a class="eco-petal" href="https://github.com/Elwinmage/ha-reeftank-component" data-repo="ha-reeftank-component" data-links="reeftank-catalog ha-reef-card reef-colorimeter" style="--a:327.273deg;--x:30.54%;--y:19.71%;--c:#c8431f">
    <img src="{{ '/assets/flower/ha-reeftank-component.webp' | relative_url }}" width="192" height="192" alt="" loading="lazy" />
    <span class="eco-name">ReefTank</span>
    <span class="eco-text"><strong>ha-reeftank-component</strong><span>O próprio aquário: cenas, seres vivos e acompanhamento dos parâmetros da água.</span></span>
  </a>
</nav>

<!-- generated:flower:end -->

{% include toc-generator.html %}

* Table of Contents / Sommaire
{:toc}


---

## <img width="38" height="37" alt="image" src="https://images.icon-icons.com/2107/PNG/512/file_type_homeassistant_icon_130543.png" /> Integrações e cartões Home Assistant

---

> Desde o Home Assistant 2026.11, o HACS faz parte do Home Assistant com o nome **Marketplace** (*Definições > Marketplace*). Num Home Assistant mais antigo, os mesmos passos funcionam no HACS.

### Integrações

#### 🐠 [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component)

**Integração local para o ecossistema Red Sea ReefBeat.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reefbeat-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reefbeat-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Gerencie seus dispositivos Red Sea ReefBeat **localmente** (sem cloud): ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.

> ⚠️ Este não é um repositório oficial da Red Sea. Uso por sua conta e risco.

**Funcionalidades principais:**
- **Controle 100% local** — sem dependência da cloud para a maioria dos dispositivos
- Detecção automática de dispositivos na rede local (com modo manual e suporte a sub-redes)
- Ícones personalizados para todos os dispositivos ReefBeat
- Notificações de atualização de firmware (com Cloud API opcional)
- Modo de atualização de configuração em tempo real
- **Regulação da dosagem** para a ReefDose: dosagem assistida a partir dos resultados de teste, salmoura regulada pela salinidade
- **Modo Poseidon** (experimental): um relé local que substitui a maior parte das consultas pelo que os dispositivos enviam, com o histórico das doses e os alarmes dos dispositivos como eventos Home Assistant
- Suporte multilíngue

<!-- generated:beat-devices:start -->

**Dispositivos suportados:**

> ✅ Suportado &nbsp;|&nbsp; 🚧 Em curso &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado

| Aparelho | Modelos | Estado |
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

**Especificidades do ReefWave:** O ReefWave é o único dispositivo ligado à cloud ReefBeat. Três modos de operação estão disponíveis — Cloud, Local e Híbrido — para que escolha o equilíbrio entre controle local total e sincronização com a app móvel ReefBeat.

**Instalação:** Disponível diretamente no [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reefbeat-component&category=integration) — pesquise "redsea" ou "reefbeat".

---

#### 🌊 [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component)

**Controle de bombas Aqua Medic via Home Assistant através da API cloud Gizwits.**

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Controle suas bombas Aqua Medic a partir do Home Assistant via API cloud Gizwits (mesmo backend da app oficial Aqua Medic).

<!-- generated:aqua-devices:start -->

**Dispositivos suportados:**

> ✅ Suportado &nbsp;|&nbsp; 🚧 Em curso &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado

| Aparelho | Estado |
|------|------|
| **EcoDrift / SmartDrift x.1 / x.3** (de circulação) | ✅ |
| **DC Runner x.1 / x.2 / x.3** (bomba de retorno) | ✅ |
| **DC Runner** (bomba do escumador) | ✅ |
| **Reefdoser EVO 3 / EVO 5** (bomba doseadora) | ✅ |
| **Reefdoser EVO 1** (bomba doseadora) | 🧪 |

<!-- generated:aqua-devices:end -->

**Funcionalidades EcoDrift / SmartDrift:**
- Ligar/desligar, tipo de onda (Pulso/Maré), modo alimentação, temporizador, modo controle 0-10V
- Modos de onda: Clássica, Sinusoidal, Aleatória, Fluxo constante
- Ligação: Independente, Master, Slave
- Controle de caudal, frequência e duração de alimentação
- Programa por períodos, até 48 períodos
- Sensores de diagnóstico completos (sobrecorrente, sobretensão, sobreaquecimento, rotor bloqueado, funcionamento a seco, UART)

**Funcionalidades DC Runner:**
- Ligar/desligar, modo alimentação (pausa 1–60 min), modo controle 0-10V
- Controle de caudal (30–100%)
- Programa por períodos, até 48 períodos
- Sensores de falha de diagnóstico (funcionamento a seco, rotor bloqueado, tensão, sobrecorrente, sobretemperatura, UART)

**Funcionalidades Reefdoser EVO 1 / EVO 3 / EVO 5:**
- Ligar/desligar, doseamento manual por canal
- Programa de doses por canal (até 24 doses por dia), modo intervalo, ativação do programa
- Calibração guiada, um canal de cada vez
- Suplemento por canal a partir do catálogo partilhado, tamanho do frasco e volume restante, dias restantes com alerta de stock baixo
- Doses e volume distribuídos hoje
- Controlo na rede local (EVO 3 / EVO 5)

[![Assistir ao vídeo](https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg)](https://www.youtube.com/watch?v=NVk8CmkF0Xc)

**Instalação:** Pesquise «Aqua Medic» em *Definições > Marketplace*.

---

<!-- generated:vson:start -->

#### 🐟 [ha-vson-component](https://github.com/Elwinmage/ha-vson-component)

Alimentadores automáticos VSON no Home Assistant através da API cloud VSON. O alimentador WP8621 também pode funcionar **totalmente local** reflashando-o com [ESPHome](https://github.com/Elwinmage/ha-vson-component/blob/main/esphome/README.md) — a mesma placa, sem cloud.

**Dispositivos suportados:**

> ✅ Suportado &nbsp;|&nbsp; 🚧 Em curso &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado

| Aparelho | Modelos | Estado |
|------|------|------|
| **WP8621 automatic fish feeder** | variants N/E/H/F/B/P/A/C | ✅ |
| **Any other VSON device** | detected | 🧪 |

<!-- generated:vson:end -->

---

<!-- generated:maintenance:start -->

#### 🐙 [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component)

**Acompanhamento de manutenção para equipamento que o Home Assistant não alcança.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-maintenance-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-maintenance-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Bombas de circulação, bombas de retorno, escumadores, reatores — tudo o que limpa à mão. Uma entrada por marca, um aparelho por equipamento, quatro entidades por tarefa: um botão que regista o trabalho, um número para o intervalo, um interruptor para silenciar os avisos e uma data para retroagir a última intervenção.

**Funções principais:**

- Predefinições para Tunze, Jebao e equipamento genérico, com os intervalos do fabricante quando publicados
- Uma biblioteca comum de 22 tarefas, traduzida em 8 idiomas
- Retroatividade, para que um equipamento novo não comece em «nunca feito»
- Serviço `reef_maintenance.reset` — cole uma etiqueta NFC na bomba e leia-a quando terminar
- Mesmo contrato `reef_role` das integrações ligadas: as tarefas aparecem na vista de manutenção do cartão

**Instalação:** Pesquise "reef-maintenance" em *Definições > Marketplace*.

<!-- generated:maintenance:end -->

---

<!-- generated:reeftank:start -->

#### 🐟 [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component)

**Uma imagem viva do seu aquário no painel.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reeftank-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-reeftank-component/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

<p align="center"><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/doc/img/preview.webp" width="70%" alt="ReefTank"/></p>

A integração por trás do cartão de aquário do ha-reef-card: a sua foto, a água iluminada pelas suas lâmpadas reais, peixes e corais animados, e os seus dispositivos e entidades. Guarda os aquários, as suas imagens e a sua fauna, e regista as alimentações.

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-freshwater-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-freshwater.mp4" type="video/mp4">
</video>
<figcaption><em>De uma foto a um aquário de água doce</em></figcaption>
</figure>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/aquarium-reef-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/aquarium-reef.mp4" type="video/mp4">
</video>
<figcaption><em>De uma foto a um recife de 2000 L</em></figcaption>
</figure>

**Funções principais:**

- Contorne a água, a areia e as rochas na sua própria foto — ou desenhe o aquário com texturas de rocha e areia
- Peixes em cardume, em águas abertas, na areia ou a espreitar da toca, que se escondem atrás das rochas à noite
- Água tingida pelas suas lâmpadas (ReefLED ou qualquer luz), corais a ondular com as bombas
- Alimentações registadas a partir de alimentadores, atalhos ou um serviço; número de peixes e corais como sensores; pH e ORP vigiados face ao histórico do próprio aquário
- Espécies do [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog), atualizadas automaticamente
- Aquário marinho, de água doce ou salobra: o editor só propõe as espécies que vivem na sua água
- Testes de água (KH, Ca, Mg, NO3, PO4…) registados a partir do cartão ou por um serviço e guardados como sensores, um por parâmetro
- O seu aquário mostrado em direto no seu lugar na vista 3D da sua casa, com [House View](https://github.com/Elwinmage/ha-house-view-component) ([vídeo](https://youtu.be/MyXz5AVbtJI))

**Instalação:** Pesquise "ReefTank" em *Definições > Marketplace*, e instale ha-reef-card para o cartão.

<!-- generated:reeftank:end -->

---

### Cartões

#### 🪸 [ha-reef-card](https://github.com/Elwinmage/ha-reef-card)

**Cartão Lovelace personalizado para painéis de recife.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/ha-reef-card.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-card/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-blue?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Lit](https://img.shields.io/badge/Lit-3.3-blue?style=flat-square&logo=lit)](https://lit.dev/)

O **Reef Card** para Home Assistant ajuda-o a gerir o seu aquário de recife diretamente a partir do painel. Combinado com [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), deteta e suporta automaticamente os seus dispositivos Red Sea (ReefBeat).

> Dispositivos não-Redsea também podem ser suportados — [solicite aqui](https://github.com/Elwinmage/ha-reef-card/discussions/2).

<!-- generated:card-devices:start -->

**Dispositivos suportados:**

> ✅ Suportado &nbsp;|&nbsp; 🚧 Em curso &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado

| Aparelho | Estado | Pontos fortes |
|------|------|------|
| **ReefDose (RSDOSE2/4)** | ✅ | Planeamento completo, doseamento manual, escorvamento e calibração, gestão de suplementos, acompanhamento do consumo, regulação da dosagem (assistida, salmoura), histórico das doses |
| **ReefMat (RSMAT250/500/1200)** | ✅ | Estado do rolo animado, avanço manual/automático/programado, estado do sensor, gráficos semanais e mensais |
| **ReefRun (RSRUN)** | ✅ | Controlo da velocidade da bomba, editor de programas, gestão da sobre-escumação |
| **ReefATO+** | ✅ | Nível de água, sonda de fugas, diagnóstico da bomba, gráfico de consumo, buzzer de fuga |
| **ReefControl (RSCONTROLPRO)** | ✅ | Sondas com barras de nível, tendências e histórico de 7 dias, calibração guiada pH/EC/ORP/temperatura, portas 12V, ATO, buzzer, régua emparelhada |
| **ReefControl (RSCONTROLLITE)** | 🧪 | Sondas com barras de nível, tendências e histórico de 7 dias, calibração guiada pH/EC/ORP/temperatura, portas 12V, ATO, buzzer, régua emparelhada |
| **ReefControl-Power (RSPOWER6)** | ✅ | Controlo por tomada, modos ligado/desligado/programa/sonda, aparelhos associados, sonda de temperatura local ou ligação ReefControl |
| **ReefControl-Power (RSPOWER8)** | 🧪 | Controlo por tomada, modos ligado/desligado/programa/sonda, aparelhos associados, sonda de temperatura local ou ligação ReefControl |
| **ReefLed (G1)** | ✅ | Céu com sol e lua, feixe com o programa do dia, cursores intensidade/cor ou branco/azul, editor de programas (kelvin ou branco/azul, nuvens), modo meteorológico, grupos com nascer escalonado, aclimatação |
| **ReefLed (G2)** | 🧪 | Céu com sol e lua, feixe com o programa do dia, cursores intensidade/cor ou branco/azul, editor de programas (kelvin ou branco/azul, nuvens), modo meteorológico, grupos com nascer escalonado, aclimatação |
| **ReefWave (RSWAVE25/45)** | ✅ | Vista animada da bomba, velocidade e direção, biblioteca de ondas, editor de programa por faixas horárias, grupos de bombas |
| **Aqua Medic EcoDrift / SmartDrift** | ✅ | Velocidade da bomba na imagem, falhas, pausa de alimentação, editor de programa por faixas horárias |
| **Aqua Medic DC Runner (return, skimmer)** | ✅ | Vista de bomba de retorno ou de escumador segundo o papel na integração, velocidade, falhas, editor de programa por faixas horárias |
| **Aqua Medic Reefdoser EVO 3 / EVO 5** | ✅ | A mesma vista da ReefDose: frasco de suplemento e tubo colorido por canal, nível e dias restantes, progresso da dose diária, doseamento manual, editor do programa de doses, calibração, fila das próximas doses |
| **Aqua Medic Reefdoser EVO 1** | 🧪 | A mesma vista da ReefDose: frasco de suplemento e tubo colorido por canal, nível e dias restantes, progresso da dose diária, doseamento manual, editor do programa de doses, calibração, fila das próximas doses |
| **Chihiros dosing pumps (2 / 4 heads)** | ✅ | A mesma vista do Reefdoser EVO, por Bluetooth através de uma integração chihiros e do ha-reeftank-component: suplemento, editor de programa, dosagem assistida, tarefas de manutenção |
| **Seneye Reef / Home / Pond** | ✅ | Anéis ou indicadores de temperatura, pH, NH3, O2 e luz, tendências, faixas dos parâmetros da água, alimenta as medições do aquário |
| **Energy Backup (reefbeatEnergyBackup)** | ✅ | Fluxos de energia da rede, da bateria e das bombas, desenhados com Power Flow Card Plus |
| **VSON fish feeder (hacked, ESPHome)** | ✅ | Imagem viva do alimentador, períodos de alimentação, aviso de reserva, alimentar agora |
| **Aquarium view (ha-reeftank-component)** | ✅ | A foto do seu aquário com dispositivos e entidades em direto, água tingida pelas suas lâmpadas, peixes e corais animados, editor de cena com sete separadores |

<!-- generated:card-devices:end -->

**Destaques ReefDose:**
- Cartão de 6 zonas: config/WiFi, estados, dosagem manual com atalhos, agendamento por cabeça com progresso circular, gestão de suplementos com imagens de marcas, e fila de próximas doses
- Suporte a fluxos de escorva e calibração
- Janelas de regulação da dosagem: dosagem assistida, salmoura com o seu gráfico de salinidade
- Biblioteca de suplementos com imagens para Red Sea, Tropic Marin, Quantum, ATI, Aqua Forest e mais

**Destaques ReefMat:**
- Cartão de 7 zonas com fundo animado que muda conforme o uso do rolo (0%–100%)
- Info em tempo real do rolo: comprimento restante, média diária, dias restantes estimados
- Controles de avanço manual, automático e agendado
- Exibição do estado do sensor de nível (conectado, desconectado, sujo)
- Gráficos de consumo semanal e mensal

**Vista de aquário:** um segundo cartão, `custom:reef-aquarium-card`, mostra uma imagem viva do seu aquário. Precisa de [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component).

**Instalação:** Disponível diretamente no [Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-reef-card&category=plugin) — pesquise "reef-card".

**Configuração:** Sem o parâmetro `device`, o cartão deteta automaticamente todos os dispositivos ReefBeat e permite-lhe escolher. Defina o parâmetro `device` para forçar um dispositivo específico.

<!-- generated:card-videos:start -->

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=Qee5LH0T9wQ"><img src="https://img.youtube.com/vi/Qee5LH0T9wQ/0.jpg" alt="Demo ReefDose" width="300"/></a><br/><em>Demo ReefDose</em></td>
<td><a href="https://www.youtube.com/watch?v=yyNyUSitb1E"><img src="https://img.youtube.com/vi/yyNyUSitb1E/0.jpg" alt="Demo ReefMat" width="300"/></a><br/><em>Demo ReefMat</em></td>
</tr>
<tr>
<td><a href="https://www.youtube.com/watch?v=Xxv38OPqiGI"><img src="https://img.youtube.com/vi/Xxv38OPqiGI/0.jpg" alt="Demo ReefRun" width="300"/></a><br/><em>Demo ReefRun</em></td>
<td><a href="https://www.youtube.com/watch?v=Ko46fHonOP4"><img src="https://img.youtube.com/vi/Ko46fHonOP4/0.jpg" alt="Demo Manutenção" width="300"/></a><br/><em>Demo Manutenção</em></td>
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
<td><a href="https://www.youtube.com/watch?v=ZtYobmQZf9k"><img src="https://img.youtube.com/vi/ZtYobmQZf9k/0.jpg" alt="Demo vista de aquário" width="300"/></a><br/><em>Demo vista de aquário</em></td>
<td><a href="https://www.youtube.com/watch?v=MyXz5AVbtJI"><img src="https://img.youtube.com/vi/MyXz5AVbtJI/0.jpg" alt="Demo House View (vista 3D da casa)" width="300"/></a><br/><em>Demo House View (vista 3D da casa)</em></td>
</tr>
</table>

<figure style="margin: 20px 0;">
<video width="100%" controls preload="none" playsinline poster="assets/videos/assisted-dosing-poster.webp" style="border-radius: 8px; background: #000;">
  <source src="assets/videos/assisted-dosing.mp4" type="video/mp4">
</video>
<figcaption><em>Dosagem assistida: KH, iodo e reef-colorimeter em três bombas doseadoras</em></figcaption>
</figure>

<!-- generated:card-videos:end -->

---

## 🔌 Infraestrutura

---

#### ⚡ [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup)

**Sistema autónomo de backup com bateria para aquários de recife Red Sea.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reefbeatEnergyBackup.svg?style=flat-square)](https://github.com/Elwinmage/reefbeatEnergyBackup/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Mantenha os seus ReefWave, ReefRun e DC Skimmer a funcionar durante cortes de energia com uma bateria LiFePO₄ 24V, um Raspberry Pi e degradação inteligente das bombas.

<img src="https://github.com/Elwinmage/reefbeatEnergyBackup/raw/main/docs/images/power-flow-card.png" />

**Funcionalidades principais:**
- **Monitorização de bateria** via INA226 (I2C) + carregador Victron BLE opcional
- **Deteção instantânea** de cortes via relé 230V no GPIO
- **Degradação progressiva** das bombas — níveis SoC calculados a partir de uma autonomia alvo
- **Failover de rede 3 níveis** — Ethernet → Wi-Fi → hotspot espelho autónomo
- **Failover 4G/LTE** — notificações e acesso cloud ReefBeat via modem USB ou tethering
- **Notificações push** via [ntfy.sh](https://ntfy.sh) (gratuito, sem conta)
- **Integração Home Assistant** — MQTT auto-discovery, entidade de atualização, blueprint de teste de bateria
- **Watchdog do modo Poseidon** — vigia o relé MQTT do ha-reefbeat-component e devolve os dispositivos ao modo normal quando ele cai
- **Auto-atualização** — verifica GitHub, botão "Instalar" no HA

**Níveis de hardware:**

| Nível | O que obtém | Orçamento |
|-------|-----------|-----------|
| **1 — Básico** | Bateria + cabos, backup passivo | ~290 € |
| **2 — Normal** *(recomendado)* | + RPi + INA226 + relé, monitorização & automação | ~402 € |
| **3 — Avançado** | + Carregador Victron BLE, disjuntor conectado, modem 4G | ~664 € |

**Instalação:**
```bash
curl -sL https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/install.sh | sudo bash
```

> Funciona sozinho ou como complemento do [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) para uma gestão de recife totalmente integrada.

---

<!-- generated:blueprints:start -->

#### 🐬 [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints)

**Blueprints de automação para todo o ecossistema.**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-reef-blueprints.svg?style=flat-square)](https://github.com/Elwinmage/ha-reef-blueprints/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Avisa-o no telemóvel das manutenções em atraso, encontradas pelo atributo comum `reef_role` para que todas as integrações fiquem cobertas, e dos aparelhos que ficaram inacessíveis. Testa os seus aquecedores um a um e avisa-o quando um relé está desligado mas o aparelho continua a consumir. Oito idiomas, um botão de importação cada.

**Instalação:** importe do repositório, um botão por idioma.

<!-- generated:blueprints:end -->

---

<!-- generated:colorimeter:start -->

#### 🧪 [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter)

**Lê os seus testes de água no lugar do olho.**

🚧 **Em desenvolvimento**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-colorimeter.svg?style=flat-square)](https://github.com/Elwinmage/reef-colorimeter/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Uma câmara impressa em 3D e uma placa ESP32-S3 com câmara: o frasco é lido sob uma luz sempre igual em frente à escala de cores do seu kit, fotografada uma vez. Temporizadores de reação, reconhecimento do teste pela cor, sozinho (ecrã e botões), a partir da sua própria página ou do Home Assistant. Cada valor é registado no ha-reeftank-component e volta com a sua tendência e a dose que uma ReefDose (redsea), um Reefdoser EVO (aquamedic) ou uma bomba Chihiros (reeftank) em doseamento assistido propõe a partir dele: sim define-a na bomba, não deixa-a pendente.

**Instalação:** peças impressas, depois uma imagem pronta gravada a partir do navegador (ESPHome); o guia, em oito idiomas, está no repositório.

<!-- generated:colorimeter:end -->

---

<!-- generated:scrubber:start -->

#### 🫧 [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber)

**Sobe o pH do aquário retirando o CO₂ do ar do escumador.**

🚧 **Em desenvolvimento**

[![GH-release](https://img.shields.io/github/v/release/Elwinmage/reef-co2-scrubber.svg?style=flat-square)](https://github.com/Elwinmage/reef-co2-scrubber/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)

Um depurador de CO₂ com recirculação (cal sodada) impresso em 3D: o ar do copo do escumador volta a passar pela cal sodada em vez de sair para a divisão. Com o seu coletor de água e o seu acompanhamento no Home Assistant: consumo da cal sodada visto por uma câmara, fluxo de ar e nível do coletor, o seu próprio cartão Lovelace e um blueprint para os três alertas.

**Instalação:** peças impressas (STL e STEP) e depois o firmware (MQTT ou ESPHome); o guia está em inglês e francês.

<!-- generated:scrubber:end -->

---

## 📐 Modelos 3D

### ReefRun DC Skimmer
#### 📦 [*Ferramenta para rotor de skimmer DC Red Sea*](https://www.thingiverse.com/thing:7313258)


<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer id="aquarium-model"
                src="assets/models/redsea-key.glb"
                alt="Chave Red Sea 3D"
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

**Demonstração em vídeo:**
<video width="100%" height="auto" controls poster="assets/models/redsea-key.png" style="border-radius: 8px; margin: 20px 0; background: #000;">
  <source src="assets/videos/redsea_skimmer.webm" type="video/webm">
  Your browser does not support the video tag.
</video>


<!-- generated:skimmer-risers:start -->

#### 📦 [*Elevadores dos pés do skimmer DC Red Sea*](https://www.thingiverse.com/thing:7420525)

Elevadores para os pés do escumador DC Red Sea, para ajustar a sua altura na sump. Quatro versões: 80, 70, 60 e 50 mm.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-skimmer-risers.glb"
                alt="Elevadores dos pés do skimmer DC Red Sea"
                camera-controls
                auto-rotate
                ar
                shadow-intensity="1"
                style="width: 100%; height: 100%; display: block;"
                exposure="1">
  </model-viewer>
</div>

### Testes da água

#### 📦 [*Organizador para testes de aquário de recife Red Sea*](https://www.thingiverse.com/thing:7429899)

Um sistema de arrumação para os kits de teste de água de recife Red Sea.

<div style="width: 100%; height: 500px; min-height: 500px; position: relative; margin: 20px 0; background: #eee; border-radius: 10px;">
  <model-viewer src="assets/models/redsea-tests-organizer.glb"
                alt="Organizador para testes de aquário de recife Red Sea"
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

## 💬 Contacto e suporte

- **Perguntas e pedidos de funcionalidades:** abra uma discussão no projeto em causa — [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component/discussions) · [ha-aquamedic-component](https://github.com/Elwinmage/ha-aquamedic-component/discussions) · [ha-reef-card](https://github.com/Elwinmage/ha-reef-card/discussions) · [ha-reef-maintenance-component](https://github.com/Elwinmage/ha-reef-maintenance-component/issues) · [ha-reeftank-component](https://github.com/Elwinmage/ha-reeftank-component/issues) · [reeftank-catalog](https://github.com/Elwinmage/reeftank-catalog/issues) · [reefbeatEnergyBackup](https://github.com/Elwinmage/reefbeatEnergyBackup/issues) · [ha-reef-blueprints](https://github.com/Elwinmage/ha-reef-blueprints/issues) · [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter/issues) · [reef-co2-scrubber](https://github.com/Elwinmage/reef-co2-scrubber/issues)
- **Relatórios de erros:** abra uma issue nesse mesmo projeto, com os detalhes.
- **Apoiar o projeto:** [![BuyMeCoffee](https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square)](https://paypal.me/Elwinmage)

<!-- generated:contact:end -->
