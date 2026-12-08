<div align="center">

# 🎓 InnovEdu — Setor Operacional

**Central de Recursos Operacionais (CRO)** · Apresentações WebSlides para gestão de avaliações impressas e digitais

[![Setor: Operacional](https://img.shields.io/badge/setor-operacional-blue.svg)](https://github.com/RONALDJORDAN/ronaldjordan.github.io)
[![Ferramenta: WebSlides 1.5.0](https://img.shields.io/badge/WebSlides-1.5.0-6B25D6.svg)](https://webslides.tv/)
[![Status: ativo](https://img.shields.io/badge/status-ativo-brightgreen.svg)](https://github.com/RONALDJORDAN/ronaldjordan.github.io)
[![Última atualização](https://img.shields.io/badge/atualizado-Dez%2F2026-orange.svg)](https://github.com/RONALDJORDAN/ronaldjordan.github.io/commits/main)
[![Licença: MIT](https://img.shields.io/badge/licença-MIT-green.svg)](LICENSE)
[![Dados: escolas.json](https://img.shields.io/badge/dados-escolas.json-6B25D6.svg)](dados/escolas.json)

---

![Capa](assets/logo.PNG)

**Ciclo de referência:** Novembro 2026 – Janeiro 2027  
**Escopo:** Avaliações impressas e digitais · Redes municipais de ensino  
**Stack:** HTML · CSS · JavaScript · WebSlides 1.5.0 (MIT) · Python (build) · React/Leaflet (mapa app)

</div>

---

## 🏷️ Tags

`setor-operacional` `webslides` `treinamento` `POP` `planejamento-operacional` `logistica-escolar` `mapeamento-escolas` `paine-de-acucar-AL` `educacao-municipal` `avaliacao-impressa` `avaliacao-digital` `dados-escolas`

---

## 📑 Índice

- [🗂️ Apresentações](#-apresentações)
- [🚀 Acesso Rápido](#-acesso-rápido)
- [🎯 Sobre](#-sobre-as-apresentações)
- [📍 Localizações das Escolas](#-localizações-das-escolas)
- [🛠️ Edição](#-edição-por-seções-treinamento-interno)
- [⌨️ Atalhos](#-atalhos-de-teclado)
- [📄 Exportar PDF](#-exportar-para-pdf)
- [🎨 Personalização](#-personalização)
- [📊 Versionamento](#-versionamento-e-changelog)
- [📚 Créditos](#-base-e-créditos)

---

## 🗂️ Apresentações

| Apresentação | Pasta | Slides | Descrição |
|-------------|-------|--------|-----------|
| **Treinamento Interno** | `Setor Operacional - Treinamento - 2026-12-02/` | 45 | POP, Diretrizes e Dúvidas, Mapeamento completo (dias + 19 escolas) |
| **Planejamento Trimestral (POP)** | `Setor Operacional - POP - Apresentação - 2026-11-09/` | 24 | 5 pilares operacionais, POP detalhado, calendário |
| **POP — Documento** | `Setor Operacional - POP - Documento - 2026-12-03/` | — | Procedimentos Operacionais Padrão em formato de leitura |
| **Logística Operacional** | `Setor Operacional - Logistica/` | 9 | Frota, rotas, entregas e fechamento dos 4 dias de operação |
| **Mapa Interativo** | `Setor Operacional - Treinamento - 2026-12-02/mapa/` | 1 | Leaflet/OSM · 19 escolas numeradas · filtro/busca · distâncias estimadas |
| **Mapa Escolar (App)** | `maps/` (build em `maps/dist/`) | — | Vite/React/Leaflet · Alagoas/PDA · mapa, escolas e logística · dados gerados de `dados/escolas.json` |

> A fonte única dos dados das escolas é [`dados/escolas.json`](dados/escolas.json). O `scripts/build_deck.py` valida os totais e gera o `mapa/dados.js` consumido pelo mapa interativo.

### Estrutura de cada pasta

```
Setor Operacional - <Nome> - AAAA-MM-DD/
├── index.html              # Apresentação completa (abre direto no navegador)
├── assets/                 # CSS, JS, imagens
│   ├── css/deck.css       # Tokens de cor + estilos customizados
│   ├── js/                # WebSlides + controllers
│   └── img/               # Capas, favicon
├── sections/               # (Treinamento) 1 arquivo por slide
└── index.template.html    # (Treinamento) Casca do deck
```

---

## 🚀 Acesso Rápido

> **Navegador apenas** — sem servidor, build ou instalação.

| Ação | Link |
|------|------|
| 🎓 **Abrir Treinamento Interno** | [Setor Operacional - Treinamento - 2026-12-02/index.html](Setor%20Operacional%20-%20Treinamento%20-%202026-12-02/index.html) |
| 🗺️ **Abrir Mapa das Escolas** | [mapa/index.html](Setor%20Operacional%20-%20Treinamento%20-%202026-12-02/mapa/index.html) |
| 📍 **Abrir Mapa Escolar (App)** | [maps/dist/index.html](maps/dist/index.html) · dev: `cd maps && npm install && npm run dev` |
| 📅 **Abrir Planejamento Trimestral** | [Setor Operacional - POP - Apresentação - 2026-11-09/index.html](Setor%20Operacional%20-%20POP%20-%20Apresenta%C3%A7%C3%A3o%20-%202026-11-09/index.html) |
| 🚚 **Abrir Logística Operacional** | [Setor Operacional - Logistica/index.html](Setor%20Operacional%20-%20Logistica/index.html) |
| 📄 **Abrir POP — Documento** | [Setor Operacional - POP - Documento - 2026-12-03/index.html](Setor%20Operacional%20-%20POP%20-%20Documento%20-%202026-12-03/index.html) |
| 🏠 **Página inicial (CRO)** | [index.html](index.html) |

> Abra os arquivos `.html` diretamente no Chrome/Edge/Firefox (`Ctrl+O` → selecione o arquivo).

---

## 🎯 Sobre as Apresentações

### 🎓 Treinamento Interno — Setor Operacional

Formação da equipe operacional para aplicação em campo nas escolas de **Pão de Açúcar**.

| Módulo | Tema | Slides |
|--------|------|--------|
| **Abertura** | Capa e visão geral | 2 |
| **Módulo 1** | Processos Operacionais Padrão (POP) | 11 |
| **Módulo 2** | Diretrizes e Dúvidas | 8 |
| **Módulo 3** | Mapeamento de Escolas / Logística | 24 |
| &nbsp;&nbsp;3.1–3.4 Dias (07, 09, 10, 11/12) | 4 |
| &nbsp;&nbsp;3.5–3.23 Escolas (19 páginas c/ mapa/distância) | 19 |
| &nbsp;&nbsp;Capa M3 | 1 |
| **Total** |  | **45** |

**Cobertura:** 19 escolas · 147 turmas · 3.078 alunos · 4 dias de aplicação (07, 09, 10, 11/12) · Mapa interativo com distâncias e tempos estimados a partir da Pousada Belvedere

**Mapa do Módulo 1 (11 páginas):** Capa do módulo · 1.1 O que vamos fazer e onde · 1.2 Kit do técnico · 1.3 Responsabilidades do técnico Innov · 1.4 Pré-avaliação · 1.5 Durante a avaliação · 1.6 Pós-avaliação · 1.7 Envio obrigatório dos dados · 1.8 Comunicação e ocorrências · 1.9 Checklist · 1.10 Erros que não podemos cometer.

**Mapa do Módulo 3 (24 páginas):** Capa · 3.1 Dia 1 (07/12) · 3.2 Dia 2 (09/12) · 3.3 Dia 3 (10/12) · 3.4 Dia 4 (11/12) — cada dia com tabelas separadas **Manhã / Tarde** e técnicos responsáveis · 3.5–3.23 uma página por escola (19) com mapa Google Maps incorporado, distância, tempo e equipe.

---

### 📅 Planejamento Trimestral — POP (Nov/2026 a Jan/2027)

Visão operacional completa do Setor Operacional da InnovEdu.

| Pilar | Descrição |
|-------|-----------|
| **1. Preparação & Logística** | Materiais didáticos impressos: recebimento, conferência, kits, distribuição |
| **2. Tablets & TACE** | Gestão de 465/600 tablets, homologação, automação com TACE |
| **3. Laboratórios Móveis** | Montagem, configuração, entrega, suporte presencial/bancada |
| **4. Suporte Tecnológico** | Intervenções de sistema, desenvolvimento sob demanda |
| **5. Atendimento Municipal** | Canal direto, triagem de chamados, relatórios e BI |

---

### 🚚 Logística Operacional — 07, 09, 10 e 11/12

Planejamento da frota e das entregas nos polos 003 e 004.

| Dia | Foco |
|-----|------|
| **Segunda · 07/12** | Alinhamento, conferência de kits e preparação das cargas |
| **Quarta · 09/12** | Operação de campo, entregas e suporte às escolas |
| **Quinta · 10/12** | Conferência, devoluções e ajustes de rota |
| **Sexta · 11/12** | Expedição final, prestação de contas e relatório |

**Frota:** 5 veículos (Van Master, Van Polo 004, Strada Branca, Strada Vermelha e Kangoo) · 9 colaboradores em campo · Coordenação: Jordan Ronald (Polo 003) e Marcone (Polo 004).

---

### 📆 POP — Documento

Procedimentos Operacionais Padrão em formato de leitura contínua.

---

## 📍 Localizações das Escolas

Todas as 19 escolas com endereço, coordenadas (latitude/longitude) e status, em ordem alfabética, estão detalhadas em [`docs/LOCALIZACOES_ESCOLAS.md`](docs/LOCALIZACOES_ESCOLAS.md).

**Resumo:** 17 escolas com coordenadas confirmadas e 2 escolas "a confirmar" sem latitude/longitude cadastrada.

---

## 🛠️ Edição por Seções (Treinamento Interno)

O `index.html` é **gerado** a partir de:
- `index.template.html` — casca fixa (head, ícones, cabeçalho, rodapé, índice)
- `sections/NN-nome.html` — um arquivo por slide

```bash
# Editar um slide → altere o arquivo em sections/
# Depois rode o build:
python scripts/build_deck.py

# Watch mode (rebuild automático):
python scripts/build_deck.py --watch
```

> A ordem dos slides = ordem alfabética dos arquivos em `sections/`. Para reordenar, renomeie (ex.: `03-...` → `30-...`).
>
> Os dados das escolas ficam em `dados/escolas.json`. O build valida os totais e regenera o `mapa/dados.js`; não edite esse arquivo manualmente.

---

## ⌨️ Atalhos de Teclado

| Tecla | Ação |
|-------|------|
| `←` / `→` | Slide anterior / próximo |
| `F` | Tela cheia |
| `I` | Abrir/fechar índice |
| `P` | Imprimir / Exportar PDF |
| `Esc` | Fechar índice |

---

## 📄 Exportar para PDF

1. Abra o `index.html` no navegador
2. Pressione **`P`** ou use o botão de impressão no rodapé
3. Destino: **Salvar como PDF**
4. Formato: **A4 paisagem**
5. ✅ Ative **Gráficos de fundo**
6. Cada slide = 1 página do PDF

---

## 🎨 Personalização

| O que | Onde |
|-------|------|
| **Cores / Tokens** | `assets/css/deck.css` → seção `:root` (um arquivo por deck) |
| **Dados das escolas** | `dados/escolas.json` (fonte única) + `python scripts/build_deck.py` |
| **Textos (decks em arquivo único)** | Edite direto no `index.html` das `<section>` |
| **Textos (Treinamento)** | Edite `sections/NN-nome.html` + `python scripts/build_deck.py` |
| **Favicon** | Substitua `assets/img/favicon.svg` (ou `assets/favicon.svg` na home) |
| **Ordem slides (POP/Logística)** | Mova blocos `<section>` dentro de `<article id="webslides">` |
| **Ordem slides (Treinamento)** | Renomeie arquivos em `sections/` + build |

---

## 📊 Versionamento e Changelog

| Versão | Data | Alterações |
|--------|------|------------|
| `1.6.0` | Dez/2026 | **Correções e consolidação:** fonte única `dados/escolas.json` + geração de `mapa/dados.js`; mapa com distâncias estimadas e traçado simplificado; homepage com 5 recursos, capas em ``, canonical/OG corrigidos, manifesto PWA e âncora `#recursos`; Logística alinhada aos dias 07/09/10/11, frota corrigida (5 veículos), numeração e conteúdo revisados; README atualizado. |
| `1.5.0` | Dez/2026 | **Módulo 3 completo:** 4 páginas de dia (manhã/tarde + técnicos) + 19 páginas por escola com mapa/distância/tempo + pasta `mapa/` com mapa interativo Leaflet (19 marcadores numerados, distâncias estimadas a partir da Pousada Belvedere, filtro/busca). Coordenadas validadas em 2+ fontes (BuscaEscola, Cidades.io, OSM, Google Maps). |
| `1.4.0` | Dez/2026 | Módulo 1 reestruturado em 10 páginas: responsabilidades do técnico, envio obrigatório dos dados, comunicação e checklist |
| `1.3.0` | Dez/2026 | Módulo 1 do treinamento desdobrado em 8 páginas (POP, tablets, aplicação) |
| `1.2.0` | Dez/2026 | Treinamento organizado em seções (`sections/`) com script de build |
| `1.1.0` | Dez/2026 | Adição da apresentação de treinamento interno |
| `1.0.0` | Nov/2026 | Primeira versão com planejamento trimestral POP |

---

## 📚 Base e Créditos

- **WebSlides 1.5.0** — Jose Luís Antúnez e contribuidores (licença MIT) → [webslides.tv](https://webslides.tv/)
- **Tipografia** — Poppins & Inter (Google Fonts)
- **Identidade visual** — InnovEdu (`#6B25D6`, `#FF3B9E`, `#A755F7`, `#FFFFFF`)
- **Conteúdo operacional** — POP InnovEdu (avaliações impressas e digitais)
- **Dados das escolas** — BuscaEscola, Cidades.io, OSM, Google Maps

---

## ⚠️ Observação Importante

> **Datas, metas e indicadores são propostas de trabalho.**  
> Valide calendário, escopo e números com a rede municipal e áreas responsáveis antes de congelar a versão final.

---

<div align="center">

**Setor Operacional · InnovEdu Soluções Educativas** · Dezembro 2026

</div>
