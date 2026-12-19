# 🎓 Projeto Final — Formação IBM Bob · DIO

> **Repositório de aprendizado prático** construído durante a Formação IBM Bob na plataforma DIO.  
> Este projeto demonstra o uso avançado do IBM Bob como assistente de desenvolvimento: slash commands, MCP Server, testes unitários e documentação técnica.

---

## 📋 Índice

- [Visão Geral](#-visão-geral)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Pré-requisitos](#-pré-requisitos)
- [Quick Start](#-quick-start)
- [Slash Commands](#-slash-commands)
- [MCP Server](#-mcp-server)
- [Testes Unitários](#-testes-unitários)
- [Documentação Completa](#-documentação-completa)
- [Prompts Utilizados no Bob](#-prompts-utilizados-no-bob)
- [Dicas de Uso do Bob](#-dicas-de-uso-do-bob)
- [Contribuindo](#-contribuindo)

---

## 🌐 Visão Geral

Este projeto é o resultado prático da **Formação IBM Bob** na DIO. Ele constrói uma plataforma de aprendizado interativo que integra:

| Componente | Tecnologia | O que faz |
|---|---|---|
| **Slash Commands** | Markdown + Bob | 3 comandos interativos no chat do Bob |
| **Base de Dados** | JSON (30 trilhas) | Repositório de trilhas DIO com metadados completos |
| **MCP Server** | TypeScript + Node.js 22 | Servidor de ferramentas acessível via API/HTTPS/SSO |
| **Testes Unitários** | Python 3.13 + unittest | 41 testes, 100% de aprovação |
| **Documentação** | Markdown | Guias técnicos, de uso e para contribuidores |

---

## 📂 Estrutura do Projeto

```
projeto_final_dio_formacao_bob/
│
├── 📄 README.md                    ← Este arquivo
├── 📄 CONTRIBUTING.md              ← Guia para contribuidores
├── 📄 .bobignore                   ← Arquivos ignorados pelo Bob
│
├── 📁 .bob/                        ← Configurações locais do Bob
│   ├── mcp.json                    ← Registro do MCP Server (workspace)
│   └── commands/                   ← Slash commands locais
│       ├── trilha.md               →  /trilha
│       ├── desafio.md              →  /desafio
│       └── certificado.md          →  /certificado
│
└── 📁 dio_explore/                 ← Código-fonte do projeto
    ├── data/
    │   └── trilhas_dio.json        ← 30 trilhas DIO (fonte de verdade)
    ├── mcp/                        ← MCP Server (TypeScript/Node.js)
    │   ├── src/index.ts            ← Código-fonte do servidor
    │   ├── build/index.js          ← Build compilado (pronto para uso)
    │   ├── package.json
    │   ├── tsconfig.json
    │   └── env.example
    ├── tests/                      ← Testes unitários e resultados
    │   ├── test_trilhas_flow.py    ← 41 testes (Python unittest)
    │   └── results/                ← Relatórios e saídas geradas
    │       ├── relatorio_testes_*.txt
    │       ├── desafio_java_intermediario.md
    │       └── certificado_humberto_java.md
    └── docs/                       ← Documentação técnica detalhada
        ├── TECHNICAL.md
        ├── SLASH_COMMANDS.md
        └── TESTS.md
```

---

## ✅ Pré-requisitos

| Ferramenta | Versão mínima | Verificar |
|---|---|---|
| **IBM Bob** | qualquer | — |
| **Node.js** | 18+ | `node --version` |
| **npm** | 9+ | `npm --version` |
| **Python** | 3.10+ | `python --version` |
| **Git** | qualquer | `git --version` |

---

## 🚀 Quick Start

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/projeto_final_dio_formacao_bob.git
cd projeto_final_dio_formacao_bob
```

### 2. Instale as dependências do MCP Server

```bash
cd dio_explore/mcp
npm install
npm run build
cd ../..
```

### 3. Abra o projeto no Bob

Abra a pasta `projeto_final_dio_formacao_bob` no Bob. O MCP Server `dio-trilhas` será carregado automaticamente via `.bob/mcp.json`.

### 4. Experimente os slash commands

No chat do Bob, digite:

```
/trilha Python
/desafio Java Intermediário
/certificado Seu Nome | Python
```

---

## ⚡ Slash Commands

Todos os comandos ficam em `.bob/commands/` e são **exclusivos deste projeto**.

### `/trilha <tecnologia>`

Consulta o `trilhas_dio.json` e retorna um plano de estudos formatado.

```
/trilha Python
/trilha Java
/trilha React
/trilha Docker
/trilha Machine Learning
```

**O que retorna:**
- Tabela de metadados (nível, módulos, XP, carga horária)
- Descrição da trilha
- Módulos inferidos com carga horária estimada
- Badges disponíveis
- Promoções ativas
- Lives ao vivo programadas

---

### `/desafio <tecnologia> [nível]`

Gera um desafio de código prático e original.

```
/desafio Python Básico
/desafio JavaScript Avançado
/desafio Java Intermediário
/desafio Docker          ← assume nível Intermediário
```

**O que retorna:**
- Enunciado contextualizado (mínimo 3 parágrafos)
- Formato de entrada e saída esperados
- Restrições técnicas (complexidade, boas práticas)
- Dica sutil
- 3 casos de teste (incluindo caso de borda)
- Recompensa em XP e badge

---

### `/certificado <nome> | <trilha>`

Emite um certificado fictício de conclusão.

```
/certificado João Silva | Python
/certificado Maria Costa | Desenvolvimento Web Full Stack com JavaScript
/certificado Humberto | Java
```

**O que retorna:**
- Certificado em caixa ASCII dentro de bloco de código
- Código único no formato `DIO-012-HUM-2026`
- Badges desbloqueadas da trilha
- Resumo da conquista em tabela

---

## 🔌 MCP Server

O servidor MCP expõe as mesmas funcionalidades dos slash commands via protocolo **Model Context Protocol**, permitindo integração com qualquer cliente MCP (Bob, aplicações externas, pipelines de automação).

### Ferramentas disponíveis

| Tool | Descrição |
|---|---|
| `listar_trilhas` | Lista todas as 30 trilhas em tabela resumida |
| `buscar_trilha` | Busca por tecnologia e retorna plano de estudos |
| `buscar_trilha_por_id` | Retorna trilha completa pelo ID numérico |
| `gerar_desafio` | Gera desafio de código com casos de teste |
| `gerar_certificado` | Emite certificado com código único |

### Como usar no Bob

O servidor já está registrado em `.bob/mcp.json`. Após abrir o projeto, use as ferramentas naturalmente:

> "Liste todas as trilhas disponíveis"  
> "Busque a trilha de Docker"  
> "Gere um certificado para João Silva na trilha de Python"

### Rodando manualmente (stdio)

```bash
cd dio_explore/mcp
node build/index.js
```

### Variáveis de ambiente

Copie `env.example` para `.env` e configure:

```bash
MCP_HTTP_PORT=3100         # Porta para modo HTTP remoto
DIO_API_KEY=               # Bearer token (vazio = sem autenticação)
DIO_DATA_PATH=             # Caminho customizado para trilhas_dio.json
```

---

## 🧪 Testes Unitários

```bash
python -X utf8 dio_explore/tests/test_trilhas_flow.py
```

**Resultado esperado:**
```
  Cobertura: 100.0%  |  ✅ APROVADO
  Relatorio: dio_explore/tests/results/relatorio_testes_YYYYMMDD_HHMMSS.txt
```

| Suite | Testes | Cobertura |
|---|---|---|
| Infraestrutura / Arquivos | 10 | 100% |
| Comando `/trilha` (Java) | 14 | 100% |
| Comando `/desafio` (Java · Intermediário) | 7 | 100% |
| Comando `/certificado` (Humberto Silva · Java) | 10 | 100% |
| **Total** | **41** | **100%** |

---

## 📚 Documentação Completa

| Documento | Conteúdo |
|---|---|
| [`docs/TECHNICAL.md`](dio_explore/docs/TECHNICAL.md) | Arquitetura, MCP Server, fluxo de dados |
| [`docs/SLASH_COMMANDS.md`](dio_explore/docs/SLASH_COMMANDS.md) | Prompts completos, parâmetros, exemplos |
| [`docs/TESTS.md`](dio_explore/docs/TESTS.md) | Guia de testes, como estender a suíte |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Como contribuir, padrões do projeto |

---

## 💬 Prompts Utilizados no Bob

Estes foram os prompts reais usados durante a construção deste projeto:

```
1. "Bob crie um slash command dentro do projeto que possa ser invocado
   pelo comando /trilha [...] /desafio [...] /certificado [...]"

2. "quero que me mostre em forma de arvore tudo o que existe dentro
   do nosso recem clonado repositorio"

3. "Bob crie arquivos de testes unitarios e teste este fluxo para atingir
   uma cobertura de 70% de aprovacao, teste os comandos /trilha para
   consultar trilhas de JAVA, que gere um arquivo de /desafio para o
   aluno e um /certificado para o mesmo. grave os resultados em um
   arquivo txt para acompanhar"

4. "Bob, quero que voce crie um MCP SERVE do projeto recem clonado
   para que futuramente pessoas possam vir acessar por meio de um
   servidor https ou sso ou via API. Use a pasta mcp para isso."

5. "Bob gostaria que voce documentace todo o projeto feito até o momento,
   com todos prompts usados, modos de uso dicas de uso e insights para
   futuros profissionais que vao aprender com nosso"
```

---

## 💡 Dicas de Uso do Bob

1. **Seja direto nos prompts** — Bob entende contexto. `"/trilha Python"` funciona sem explicações adicionais.
2. **Use o histórico da conversa** — Bob mantém contexto. Depois de `/trilha Java`, um `/desafio` sem argumentos ainda entenderá que é Java.
3. **Itere em cima das respostas** — Peça refinamentos: "adicione mais um módulo avançado ao plano".
4. **Combine slash commands com MCP** — Os slash commands são para interação no chat; as MCP tools são para integração programática com outros sistemas.
5. **Leia os arquivos gerados** — Os relatórios em `tests/results/` são fonte de verdade sobre o estado do projeto.

---

## 🤝 Contribuindo

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md) para o guia completo.

---

## 📄 Licença

MIT © DIO - Digital Innovation One

---

> Projeto construído com ❤️ usando **IBM Bob** · **DIO** · **Node.js** · **Python** · **TypeScript**
