# InnovEdu — Setor Operacional

**Planejamento de Processos Operacionais — POP** e **Treinamento Interno**

[![Setor: Operacional](https://img.shields.io/badge/setor-operacional-blue.svg)](https://github.com)
[![Ferramenta base: WebSlides 1.5.0](https://img.shields.io/badge/WebSlides-1.5.0-purple.svg)](https://webslides.tv/)
[![Licença: MIT](https://img.shields.io/badge/licença-MIT-green.svg)](LICENSE)
[![Status: ativo](https://img.shields.io/badge/status-ativo-green.svg)](https://github.com)

---

## 📋 Identificação

| Campo | Valor |
|-------|-------|
| **Organização** | InnovEdu |
| **Setor** | Operacional |
| **Ferramenta base** | WebSlides 1.5.0 (HTML/CSS/JS, licença MIT) |
| **Ciclo de referência** | Novembro/2026 a Janeiro/2027 |
| **Escopo** | Avaliações impressas e digitais — redes municipais de ensino |

---

## 🗂️ Apresentações

Cada apresentação fica em sua própria pasta, nomeada com o padrão:

```
Setor Operacional - <Nome> - AAAA-MM-DD
```

### Pastas de apresentação

| Pasta | Descrição | Slides |
|-------|-----------|--------|
| `Setor Operacional - POP - Apresentação - 2026-11-09/` | Planejamento trimestral POP (ciclo 4) | 24 slides |
| `Setor Operacional - Treinamento - 2026-12-02/` | Treinamento interno — POP, Diretrizes e Dúvidas, Mapeamento | 5 slides |

### Conteúdo de cada pasta de apresentação

| Arquivo/Pasta | Função |
|---------------|--------|
| `index.html` | Apresentação HTML com todos os slides |
| `assets/` | CSS, JS e imagens da apresentação |

---

## 🎯 Sobre as apresentações

**POP — Planejamento trimestral (Nov/2026 a Jan/2027)**

Apresentação principal do planejamento operacional do Setor Operacional da InnovEdu, organizada em módulos: definição do setor, preparação & logística, tablets, TACE, laboratórios móveis, suporte tecnológico, atendimento municipal, POP (procedimentos operacionais padrão), planejamento trimestral e encerramento.

**Treinamento Interno — Rumo à Pão de Açúcar**

Apresentação de treinamento da equipe do Setor Operacional, composta por:
- Capa principal: Rumo à Pão de Açúcar
- Capa do Módulo 1 — Processos Operacionais Padrão (POP)
- Capa do Módulo 2 — Diretrizes e Dúvidas
- Capa do Módulo 3 — Mapeamento de escolas e logística
- Considerações finais

Não há dependências de servidor, build ou instalação: basta abrir o `index.html` no navegador.

---

## 🚀 Como abrir e apresentar

1. Abra o arquivo **`index.html`** no navegador (Chrome, Edge ou Firefox).
2. Não é necessário instalar nada nem rodar servidor local.
3. Para apresentar em tela cheia, pressione **`F`**.
4. Para navegar, use as setas do teclado, swipe em telas de toque ou os botões na tela.

### Atalhos de teclado

| Tecla | Ação |
|-------|------|
| `←` / `→` | Navegar entre os slides (anterior / próximo) |
| `F` | Alternar tela cheia |
| `I` | Abrir/fechar o índice navegável |
| `P` | Imprimir / exportar para PDF |
| `Esc` | Fechar o índice |

---

## 🛠️ Ferramenta base — WebSlides 1.5.0

O motor dessas apresentações é o **WebSlides 1.5.0**, uma biblioteca open source (licença MIT) para criar apresentações, landings e longforms em HTML.

- Funciona direto no navegador, sem servidor nem build
- Navegação por teclado, swipe e botões na tela
- Índice automático, contador de slides e barra de progresso
- Suporte a tela cheia (`F`) e exportação para PDF (`P`)
- Estilização via CSS com tokens centralizados em `assets/css/deck.css`

Referência oficial: [webslides.tv](https://webslides.tv/)

---

## ✅ O que já está pronto

- ✅ Apresentação POP com 24 slides e hierarquia visual
- ✅ Apresentação de treinamento interno com 5 slides
- ✅ Navegação por teclado, swipe e botões de controle
- ✅ Barra de progresso e contador de slides
- ✅ Índice navegável gerado automaticamente a partir de `data-title` / `data-section`
- ✅ Tema claro/escuro automático conforme o slide
- ✅ Layout responsivo (desktop, tablet e celular)
- ✅ Estilos de impressão para exportação em PDF (A4 paisagem)
- ✅ Tokens de cor centralizados em `assets/css/deck.css`

---

## 📄 Exportar para PDF

1. Abra o `index.html` no navegador.
2. Pressione **`P`** ou use o botão de impressão no rodapé.
3. No destino, escolha **Salvar como PDF**.
4. Use o formato **A4 paisagem** e ative a opção **Gráficos de fundo**.
5. Cada slide ocupa uma página do PDF.

---

## 🎨 Personalização

- **Cores:** edite os tokens CSS em `assets/css/deck.css` (seção `:root`).
- **Textos e dados:** edite diretamente o `index.html` dentro das `<section>` correspondentes.
- **Favicon:** substitua `assets/img/favicon.svg`.
- **Ordem dos slides:** mova os blocos `<section>` dentro de `<article id="webslides">` e ajuste o número nos comentários.

---

## 🔧 Solução de problemas

| Problema | Possível causa | Solução |
|----------|----------------|---------|
| Apresentação não abre | Caminho do arquivo incorreto | Abra o `index.html` diretamente pelo navegador (`Ctrl+O`) |
| Índice não aparece | `data-title` ausente ou mal formado | Verifique os atributos `data-title` e `data-section` nas seções |
| Cores não mudaram | Cache do navegador | Pressione `Ctrl+F5` para recarregar os assets |
| PDF com fundo branco | "Gráficos de fundo" desativado | Ative a opção nas configurações de impressão do navegador |
| Layout quebrado no celular | Zoom ou orientação bloqueada | Use modo retrato/paisagem normalmente; o deck é responsivo |

---

## 🤝 Contribuição

1. Preencha os campos marcados com `—` e `class="fill"` conforme os dados forem confirmados.
2. Atualize o mapa de slides se adicionar ou remover seções.
3. Mantenha os tokens de cor e a tipografia consistentes com a identidade da InnovEdu.
4. Valide o calendário, escopo e indicadores com a rede municipal antes de congelar a versão final.
5. Abra um pull request descrevendo o que foi preenchido ou ajustado.

---

## 📊 Versionamento e changelog

| Versão | Data | Alterações |
|--------|------|------------|
| 1.0.0 | Nov/2026 | Primeira versão com 24 slides do planejamento trimestral POP |
| 1.1.0 | Dez/2026 | Adição da apresentação de treinamento interno (5 slides) |

---

## 📚 Base e créditos

- **WebSlides 1.5.0** — Jose Luís Antúnez e contribuidores (licença MIT)
- **Tipografia** — Poppins e Inter (Google Fonts)
- **Tokens visuais** — paleta da identidade InnovEdu (`#6B25D6`, `#FF3B9E`, `#F87185`, `#A755F7`, `#FFFFFF`)
- **Conteúdo operacional** — baseado no POP InnovEdu (avaliações impressas e digitais)

---

## ⚠️ Observação importante

As datas de semana, metas e indicadores são uma **proposta de trabalho**. Valide o calendário, o escopo e os números com a rede municipal e as áreas responsáveis antes de congelar a versão final da apresentação.
