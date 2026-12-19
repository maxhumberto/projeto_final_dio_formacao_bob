# ⚡ Slash Commands — Guia Completo

> Referência de uso, prompts internos, parâmetros, exemplos avançados e dicas para os três slash commands do projeto DIO.

---

## Sumário

- [O que são Slash Commands no Bob](#o-que-são-slash-commands-no-bob)
- [Como os comandos funcionam internamente](#como-os-comandos-funcionam-internamente)
- [Comando /trilha](#comando-trilha)
- [Comando /desafio](#comando-desafio)
- [Comando /certificado](#comando-certificado)
- [Fluxo completo de aprendizado](#fluxo-completo-de-aprendizado)
- [Dicas avançadas de uso](#dicas-avançadas-de-uso)
- [Troubleshooting](#troubleshooting)
- [Insights para profissionais](#insights-para-profissionais)

---

## O que são Slash Commands no Bob

Slash commands são atalhos de prompt armazenados como arquivos Markdown. Ao digitar `/nome` no chat, o Bob carrega o arquivo correspondente, substitui os argumentos e executa o prompt como uma instrução ao LLM.

**Vantagens sobre prompts manuais:**
- Reutilizáveis sem digitação repetitiva
- Versionáveis junto ao código-fonte (Git)
- Escopo de projeto — só aparecem no workspace correto
- Facilmente compartilháveis com a equipe

**Localização no projeto:**
```
.bob/commands/
├── trilha.md         → /trilha
├── desafio.md        → /desafio
└── certificado.md    → /certificado
```

---

## Como os Comandos Funcionam Internamente

```
Usuário digita:   /trilha Python
                        ↓
Bob carrega:      .bob/commands/trilha.md
                        ↓
Substitui:        $ARGUMENTS  →  "Python"
                        ↓
Monta prompt:     "O usuário quer consultar uma trilha... A tecnologia desejada é: Python
                   Siga estes passos:
                   1. Leia o arquivo dio_explore/data/trilhas_dio.json
                   ..."
                        ↓
LLM executa:      lê JSON → filtra → formata → responde
```

A substituição de `$ARGUMENTS` é simples: **tudo que vier após o nome do comando** vira uma string única. Por isso os prompts são escritos para interpretar esse valor de forma flexível.

---

## Comando `/trilha`

**Arquivo:** `.bob/commands/trilha.md`  
**Propósito:** Consultar uma trilha de aprendizado pelo nome da tecnologia.

### Sintaxe

```
/trilha <tecnologia>
```

### Parâmetros

| Parâmetro | Obrigatório | Descrição |
|---|---|---|
| `<tecnologia>` | ✅ | Nome da tecnologia ou parte do nome da trilha |

### Exemplos de uso

```
/trilha Python
/trilha Java
/trilha React
/trilha Docker
/trilha Machine Learning
/trilha Kubernetes
/trilha TypeScript
/trilha desenvolvimento web     ← busca por substring no nome
```

### Comportamento esperado

| Situação | Resposta |
|---|---|
| **1 resultado** | Plano de estudos completo com tabela, módulos, badges, promoções e lives |
| **Múltiplos resultados** | Lista das correspondências e pede para escolher pelo ID |
| **Nenhum resultado** | Mensagem educada + lista de todas as tecnologias disponíveis |

### Saída gerada (formato)

```markdown
# 📚 Plano de Estudos — {nome}

> **Plataforma:** DIO · [Acessar](https://web.dio.me/home)

| Campo | Valor |
|---|---|
| 🎯 Tecnologia | {tecnologia} |
| 📊 Nível | {nivel} |
...

## 📝 Descrição
...

## 🗂 Módulos do Curso
| # | Módulo | Carga Horária |
...

## 🏅 Badges Disponíveis
...

## 🎉 Promoções Ativas
...

## 📡 Lives ao Vivo Programadas
...
```

### Prompt interno completo

```markdown
---
description: Busca uma trilha no arquivo trilhas_dio.json pela tecnologia e exibe
             um plano de estudos formatado com todos os módulos.
---

O usuário quer consultar uma trilha de estudos da DIO.
A tecnologia desejada é: **$ARGUMENTS**

Siga estes passos:

1. Leia o arquivo `dio_explore/data/trilhas_dio.json`.
2. Localize a trilha cujo campo `tecnologia` ou `nome` contenha
   (case-insensitive) o termo informado em `$ARGUMENTS`.
   Se encontrar mais de uma, liste todas as correspondências
   e peça ao usuário para escolher uma pelo `id`.
3. Se nenhuma trilha for encontrada, informe educadamente e
   liste todas as tecnologias disponíveis no arquivo.
4. Quando uma trilha for identificada, apresente o plano de
   estudos no formato Markdown especificado...
```

---

## Comando `/desafio`

**Arquivo:** `.bob/commands/desafio.md`  
**Propósito:** Gerar um desafio de código prático, contextualizado com a trilha DIO.

### Sintaxe

```
/desafio <tecnologia> [nível]
```

### Parâmetros

| Parâmetro | Obrigatório | Padrão | Valores aceitos |
|---|---|---|---|
| `<tecnologia>` | ✅ | — | Qualquer tecnologia |
| `[nível]` | ❌ | `Intermediário` | `Básico`, `Intermediário`, `Avançado` |

### Exemplos de uso

```
/desafio Python Básico
/desafio Python Intermediário
/desafio Python Avançado
/desafio JavaScript Avançado
/desafio Java Intermediário
/desafio Docker               ← usa nível Intermediário por padrão
/desafio React                ← usa nível Intermediário por padrão
```

### Tipos de desafio gerados (aleatório a cada chamada)

O LLM varia o tipo do desafio a cada invocação:

| Tipo | Exemplo |
|---|---|
| Algoritmo | Implementar busca binária, ordenação, etc. |
| Manipulação de dados | Parsear JSON/CSV, transformar estruturas |
| API REST | Criar endpoint com regras de negócio |
| Estrutura de dados | Implementar fila, pilha, árvore |
| Refatoração | Melhorar código legado com boas práticas |
| Integração | Conectar banco de dados, serviço externo |

### Saída gerada (formato)

```markdown
# ⚔️ Desafio DIO — {tecnologia} · Nível {nivel}

> Gerado aleatoriamente para a trilha **{nome da trilha}**

## 📋 Enunciado
{3+ parágrafos com contexto, problema e requisitos}

## 📥 Entrada Esperada
{Formato e exemplo concreto}

## 📤 Saída Esperada
{Formato e exemplo concreto}

## 📌 Restrições e Requisitos
- {3 a 6 restrições técnicas}

## 💡 Dica
{Orientação sutil sem entregar a solução}

## 🧪 Casos de Teste
| # | Entrada | Saída Esperada |
| 1 | ...     | ...            |
| 2 | ...     | ...            |
| 3 | (borda) | ...            |

## 🏅 Recompensa ao Concluir
- +{XP} XP
- Badge: {nome}
```

### Prompt interno completo

```markdown
---
description: Gera um desafio de código aleatório baseado na tecnologia e
             nível informados pelo usuário.
---

O usuário quer um desafio de código. Os argumentos fornecidos são: **$ARGUMENTS**

Interprete `$ARGUMENTS` como: `{tecnologia} {nivel}`
(ex: `Python Básico`, `JavaScript Avançado`, `Java Intermediário`).
Se apenas a tecnologia for fornecida, assuma nível **Intermediário**.
Se nenhum argumento for fornecido, peça ao usuário que informe
a tecnologia e o nível desejado.

Siga estes passos:
1. Leia o arquivo `dio_explore/data/trilhas_dio.json` e verifique
   se existe uma trilha correspondente...
2. Gere **um único desafio de código** original, prático e realista...
3. Apresente o desafio no seguinte formato Markdown...
```

---

## Comando `/certificado`

**Arquivo:** `.bob/commands/certificado.md`  
**Propósito:** Emitir um certificado fictício de conclusão de trilha.

### Sintaxe

```
/certificado <nome do aluno> | <tecnologia ou nome da trilha>
```

### Separadores aceitos

O separador entre nome e trilha pode ser qualquer um destes:
- `|` (pipe) — recomendado
- `,` (vírgula)
- Espaço após o nome (Bob infere o corte)

### Exemplos de uso

```
/certificado João Silva | Python
/certificado Maria Costa | Desenvolvimento Web Full Stack com JavaScript
/certificado Humberto | Java
/certificado Ana Lima | Machine Learning
/certificado Pedro | Docker
```

### Código do certificado

Formato: `DIO-{id com 3 dígitos}-{3 primeiras letras do nome em maiúsculo}-{ano}`

| Aluno | Trilha ID | Código gerado |
|---|---|---|
| João Silva | 1 (Python) | `DIO-001-JOA-2026` |
| Humberto Silva | 12 (Java) | `DIO-012-HUM-2026` |
| Ana Lima | 3 (ML) | `DIO-003-ANA-2026` |

### Saída gerada (formato)

```
╔══════════════════════════════════════════════════════════════════╗
║           🎓  CERTIFICADO DE CONCLUSÃO  🎓                       ║
║                  Digital Innovation One                          ║
╠══════════════════════════════════════════════════════════════════╣
║  Certificamos que                                                ║
║                  NOME DO ALUNO EM MAIÚSCULO                     ║
║  concluiu com êxito a trilha de aprendizado:                    ║
║  ▸ {nome da trilha}                                             ║
║  Tecnologia : {tecnologia}                                      ║
║  Nível      : {nivel}                                           ║
║  Módulos    : {numero_de_modulos} módulos concluídos            ║
║  Carga      : {carga_horaria_total_horas} horas                 ║
║  XP obtido  : {xp_total} XP                                     ║
╠══════════════════════════════════════════════════════════════════╣
║  Emitido em : {data}                                            ║
║  Código     : DIO-012-HUM-2026                                  ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## Fluxo Completo de Aprendizado

Este é o fluxo recomendado para explorar uma tecnologia do início ao certificado:

```
1️⃣  /trilha Python
       ↓ Veja o plano de estudos, módulos, XP e lives
       
2️⃣  /desafio Python Básico
       ↓ Resolva o desafio, praticando os conceitos do módulo 1
       
3️⃣  /desafio Python Intermediário
       ↓ Avance para desafios mais complexos
       
4️⃣  /desafio Python Avançado
       ↓ Prove domínio da tecnologia
       
5️⃣  /certificado Seu Nome | Python
       ↓ Emita o certificado de conclusão
```

---

## Dicas Avançadas de Uso

### 1. Use contexto de conversa

Depois de `/trilha Java`, o Bob sabe que você está estudando Java. Você pode pedir:

```
/desafio                          ← pode omitir a tecnologia se o contexto for claro
"baseado no módulo 3 desta trilha, gere um desafio sobre herança em Java"
```

### 2. Peça variações do mesmo desafio

```
/desafio Python Avançado
"gere outro desafio diferente"    ← o Bob varia o tipo (algoritmo → API → dados)
"agora um desafio de estruturas de dados em Python"
```

### 3. Combine com perguntas de aprofundamento

```
/trilha Docker
"explique melhor o módulo de Kubernetes desta trilha"
"quais são os pré-requisitos antes de começar esta trilha?"
"me dê um roadmap de estudo de 30 dias para esta trilha"
```

### 4. Use a dica do /desafio antes de desistir

```
/desafio Java Intermediário
"mostre a dica"                   ← o Bob mostra a seção 💡 Dica
"mostre a solução"                ← o Bob pode revelar uma implementação de referência
```

### 5. Personalize o certificado

```
/certificado Dr. Paulo Salave'a | Machine Learning
/certificado Prof. Ana Souza | Desenvolvimento Web Full Stack com JavaScript
```

---

## Troubleshooting

### O comando não aparece no autocomplete

**Causa:** O arquivo não está em `.bob/commands/` ou o Bob não reconheceu o workspace.  
**Solução:** Verifique se o arquivo existe e reabra o workspace no Bob.

### `/trilha Xpto` retorna "não encontrado"

**Causa:** A tecnologia não existe no `trilhas_dio.json`.  
**Solução:** Use `/trilha` sem argumentos para ver a lista completa, ou busque por substring (`/trilha web`).

### O certificado aparece sem a caixa ASCII formatada

**Causa:** Exibição em cliente que não suporta fontes monoespaçadas.  
**Solução:** Copie o bloco de código Markdown para um editor como VS Code ou Obsidian.

### O desafio está muito fácil/difícil

**Solução:** Especifique o nível explicitamente: `/desafio Python Avançado`

---

## Insights para Profissionais

### Por que slash commands e não apenas perguntar ao Bob?

| Aspecto | Pergunta livre | Slash command |
|---|---|---|
| Consistência da resposta | Variável | Alta (prompt fixo) |
| Facilidade de uso | Exige conhecer o formato | Um comando curto |
| Versionamento | Não | Sim (no Git) |
| Reaproveitamento em equipe | Difícil | Fácil (compartilhar `.bob/commands/`) |
| Documentação do comportamento | Implícita | Explícita (no próprio arquivo) |

### A anatomia de um bom slash command

1. **`description` clara** — aparece no autocomplete e orienta o usuário
2. **Instrução de interpretação de `$ARGUMENTS`** — como parsear e quais defaults usar
3. **Passos numerados** — o LLM segue melhor uma lista ordenada
4. **Formato de saída especificado** — garante consistência entre invocações
5. **Cross-reference para outros comandos** — cria uma jornada de uso natural

### Como reusar este padrão em outros projetos

Qualquer projeto que tenha dados estruturados em JSON pode se beneficiar desta abordagem:

```
/produto {nome}        → busca no catalogo.json e retorna ficha técnica
/bug {id}              → busca no backlog.json e retorna contexto completo
/deploy {ambiente}     → lê config.json e gera checklist de deploy
/changelog {versao}    → busca no releases.json e formata notas de lançamento
```

O padrão é sempre o mesmo: **dado em JSON + prompt em Markdown = comando poderoso**.
