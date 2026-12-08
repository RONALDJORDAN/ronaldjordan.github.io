<div align="center">

# Mapa Escolar — Alagoas

Sistema web para visualização e gestão da rede escolar municipal de Alagoas, com mapa interativo, cadastro de escolas, aplicações e logística.

![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![Leaflet](https://img.shields.io/badge/Leaflet-1.9-199900?logo=leaflet&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ESM-F7DF1E?logo=javascript&logoColor=black)
![Status](https://img.shields.io/badge/status-privado-lightgrey)

</div>

## Sobre

Aplicação front-end para consulta e operação da rede escolar: navegação em mapa estilo Google Maps, busca por município/escola/INEP, cadastro de escolas, painel logístico e visão executiva com indicadores.

## Funcionalidades

- **Mapa interativo** com Leaflet, clusters e contorno geográfico de Alagoas
- **Escolas**: cadastro e consulta (INEP, turno, alunos, localização) — espelha as 19 escolas do Módulo 3 do Treinamento
- **Logística**: painel de avaliações e acompanhamento operacional
- **Dashboard**: indicadores e visão executiva
- **Busca global** integrada à navegação entre páginas
- **Páginas de erro** dedicadas (404/402)

## Páginas

| Página | Arquivo | Descrição |
|--------|---------|-----------|
| Mapa | `index.html` | Mapa principal com escolas e municípios |
| Escolas | `escolas.html` | Cadastro e listagem de escolas |
| Logística | `logistica.html` | Painel logístico e avaliações |

## Estrutura do projeto

```text
maps/
├── index.html, escolas.html, logistica.html
├── 404.html, 402.html
├── public/
│   └── data/
│       ├── alagoas.geo.json
│       ├── municipios.json
│       ├── escolas.json
│       └── logistica.json
├── src/
│   ├── main.jsx            # Mapa principal
│   ├── escolas.jsx         # Página de escolas
│   ├── logistica.jsx       # Painel logístico
│   ├── components.js/.css  # Componentes compartilhados (navbar, toast)
│   ├── styles.css          # Estilos principais
│   └── ui-improvements.css # Ajustes de UI
├── escolas/                # Dados/scripts auxiliares por escola/município
├── dist/                   # Build de produção
├── vite.config.js
└── package.json
```

## Como executar

### Pré-requisitos

- [Node.js](https://nodejs.org/) (com npm)

### Windows (atalho)

Execute `start-dev.bat` (duplo clique). O script verifica o ambiente, instala dependências se necessário e inicia o servidor.

### Terminal

```bash
npm install
npm run dev
```

A aplicação ficará disponível em `http://localhost:5173` (porta padrão do Vite).

## Scripts

| Comando | Descrição |
|---------|-----------|
| `npm run dev` | Inicia o servidor de desenvolvimento |
| `npm run build` | Gera o build de produção em `dist/` |
| `npm run preview` | Serve localmente o build de produção |

## Dados

Os arquivos de dados ficam em `public/data/`:

- `alagoas.geo.json` — contorno geográfico do estado
- `municipios.json` — municípios de Alagoas (IBGE, contrato, volumetria)
- `escolas.json` — escolas (INEP, turno, alunos, coordenadas)
- `logistica.json` — registros de logística/avaliações

## Tecnologias

- [Vite](https://vitejs.dev/) — build e servidor de desenvolvimento
- [React](https://react.dev/) — interface
- [Leaflet](https://leafletjs.com/) + [leaflet.markercluster](https://github.com/Leaflet/Leaflet.markercluster) — mapas e agrupamento de marcadores
- CSS customizado para layout e componentes

## Observações

- O diretório `dist/` contém artefatos de build gerados.
- Projeto de uso interno/restrito (`private` no `package.json`).
