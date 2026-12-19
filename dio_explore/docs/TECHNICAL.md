# 🏗️ Documentação Técnica — DIO Trilhas

> Arquitetura completa, fluxo de dados, MCP Server e guia de extensão do projeto.

---

## Sumário

- [Visão Arquitetural](#visão-arquitetural)
- [Fonte de Dados](#fonte-de-dados-trilhasdio-json)
- [Camada 1 — Slash Commands](#camada-1--slash-commands-bob)
- [Camada 2 — MCP Server](#camada-2--mcp-server)
- [Fluxo de Dados](#fluxo-de-dados)
- [Segurança e Autenticação](#segurança-e-autenticação)
- [Como Estender o Projeto](#como-estender-o-projeto)
- [Referências](#referências)

---

## Visão Arquitetural

O projeto opera em duas camadas complementares:

```
┌─────────────────────────────────────────────────────────┐
│                    IBM Bob (Chat UI)                      │
│                                                           │
│  /trilha    /desafio    /certificado                      │
│      ↓           ↓           ↓                           │
│  .bob/commands/*.md   (Slash Commands — Camada 1)        │
│                                                           │
│  ←─────────────── lê ──────────────────────→            │
│  dio_explore/data/trilhas_dio.json (Fonte de Verdade)    │
│                                                           │
│  MCP Tool Calls (Camada 2)                               │
│  ↕ stdio transport                                        │
│  dio_explore/mcp/build/index.js (MCP Server)             │
└─────────────────────────────────────────────────────────┘
         ↕ (futuro: HTTP/SSO/API)
┌─────────────────────────────────────────────────────────┐
│          Clientes Externos / Automações                   │
│  (outros agentes, pipelines CI/CD, apps web)             │
└─────────────────────────────────────────────────────────┘
```

**Princípio de design:** A fonte de verdade é **sempre** o arquivo `trilhas_dio.json`. Tanto os slash commands quanto o MCP Server leem o mesmo arquivo — não há sincronização a gerenciar.

---

## Fonte de Dados — `trilhas_dio.json`

**Localização:** `dio_explore/data/trilhas_dio.json`

### Estrutura raiz

```json
{
  "plataforma": "DIO - Digital Innovation One",
  "url": "https://web.dio.me/home",
  "ultima_atualizacao": "2026-12-19",
  "total_trilhas": 30,
  "trilhas": [ ... ]
}
```

### Estrutura de cada trilha

```json
{
  "id": 12,
  "nome": "Desenvolvimento de APIs com Spring Boot",
  "tecnologia": "Java / Spring Boot / Maven",
  "nivel": "Intermediário",
  "numero_de_modulos": 10,
  "xp_total": 6500,
  "carga_horaria_total_horas": 48,
  "acesso_vitalicio": true,
  "certificado": true,
  "descricao": "...",
  "badges_disponiveis": [
    { "nome": "Spring Initializr", "tipo": "conclusao", "raridade": "incomum" },
    { "nome": "RESTful Architect", "tipo": "desafio",   "raridade": "raro"    },
    { "nome": "Java Champion DIO", "tipo": "projeto",   "raridade": "épico"   }
  ],
  "promocoes": [
    { "descricao": "Certificado co-branded com parceiro Bradesco Tech", "validade": "2027-12-31" }
  ],
  "lives_ao_vivo": [
    { "titulo": "...", "data": "2027-02-06", "horario": "19:30", "instrutor": "Luciana Freitas" }
  ]
}
```

### Regras de validação

| Campo | Tipo | Obrigatório | Notas |
|---|---|---|---|
| `id` | integer | ✅ | Único, sequencial a partir de 1 |
| `nome` | string | ✅ | Título completo da trilha |
| `tecnologia` | string | ✅ | Pode conter `/` para stacks múltiplas |
| `nivel` | string | ✅ | `"Básico"`, `"Intermediário"` ou `"Avançado"` |
| `numero_de_modulos` | integer | ✅ | ≥ 1 |
| `xp_total` | integer | ✅ | > 0 |
| `carga_horaria_total_horas` | integer | ✅ | > 0 |
| `badges_disponiveis` | array | ✅ | Pode ser vazio `[]` |
| `raridade` das badges | string | ✅ | `"comum"`, `"incomum"`, `"raro"`, `"épico"`, `"lendário"` |

---

## Camada 1 — Slash Commands (Bob)

Os slash commands são arquivos Markdown em `.bob/commands/`. O Bob os descobre automaticamente e os expõe como `/nome-do-arquivo`.

### Como o Bob processa um slash command

1. O usuário digita `/trilha Python` no chat
2. Bob carrega `.bob/commands/trilha.md`
3. Substitui `$ARGUMENTS` por `Python`
4. Executa o prompt resultante usando o LLM
5. O LLM lê o `trilhas_dio.json` via ferramentas de arquivo e gera a resposta

### Anatomia de um arquivo de comando

```markdown
---
description: Texto que aparece no autocomplete do Bob
---

Instrução para o LLM. Os argumentos do usuário chegam em **$ARGUMENTS**.

Siga estes passos:
1. ...
2. ...

Formato de saída esperado:
# Título
...
```

### Por que `$ARGUMENTS` e não parâmetros nomeados?

O Bob injeta tudo que vier após o nome do comando como uma string única em `$ARGUMENTS`. O prompt é responsável por interpretar essa string — isso dá flexibilidade para aceitar formatos variados sem configuração extra.

---

## Camada 2 — MCP Server

### Stack técnica

| Dependência | Versão | Papel |
|---|---|---|
| `@modelcontextprotocol/sdk` | ^1.32.3 | Framework MCP (McpServer, StdioServerTransport) |
| `zod` | ^3.25.0 | Validação e schema das ferramentas |
| `typescript` | ^5.7.0 | Compilação |
| `@types/node` | ^22.0.0 | Tipos Node.js |

### Estrutura do código

```
src/index.ts
├── Imports e tipos TypeScript
├── Helpers (carregarDados, buscarTrilhasPorTermo, formatarData, gerarCodigoCertificado)
├── McpServer({ name: "dio-trilhas-mcp-server", version: "1.0.0" })
├── server.registerTool("listar_trilhas", ...)
├── server.registerTool("buscar_trilha", ...)
├── server.registerTool("buscar_trilha_por_id", ...)
├── server.registerTool("gerar_desafio", ...)
├── server.registerTool("gerar_certificado", ...)
└── main() → StdioServerTransport → server.connect()
```

### Padrão de resposta de cada tool

```typescript
// Sucesso
return { content: [{ type: "text", text: "..." }] };

// Erro recuperável (Bob pode se auto-corrigir)
return {
  content: [{ type: "text", text: "Descrição do erro" }],
  isError: true,
};
```

### Registro em `.bob/mcp.json`

```json
{
  "mcpServers": {
    "dio-trilhas": {
      "command": "node",
      "args": ["${workspaceFolder}/dio_explore/mcp/build/index.js"],
      "env": {
        "DIO_DATA_PATH": "${workspaceFolder}/dio_explore/data/trilhas_dio.json",
        "DIO_API_KEY": "${env:DIO_API_KEY}"
      }
    }
  }
}
```

**Variáveis suportadas pelo Bob em `mcp.json`:**

| Variável | Valor resolvido |
|---|---|
| `${workspaceFolder}` | Caminho absoluto da pasta do projeto |
| `${env:NOME}` | Variável de ambiente do processo Bob |
| `${secret:NOME}` | Segredo do MCP secret store (se configurado) |

### Protocolo MCP — Handshake

```
Cliente → { "method": "initialize", "params": { "protocolVersion": "2024-11-05", ... } }
Servidor ← { "result": { "protocolVersion": "2024-11-05", "capabilities": { "tools": { "listChanged": true } }, "serverInfo": { "name": "dio-trilhas-mcp-server", "version": "1.0.0" } } }
Cliente → { "method": "tools/list" }
Servidor ← { "result": { "tools": [ ... ] } }
```

---

## Fluxo de Dados

### Fluxo do `/trilha Java`

```
Usuário → "/trilha Java"
    ↓
Bob carrega .bob/commands/trilha.md
    ↓
$ARGUMENTS = "Java"
    ↓
LLM recebe o prompt montado
    ↓
LLM chama tool de leitura de arquivo em dio_explore/data/trilhas_dio.json
    ↓
Filtra trilhas onde tecnologia.includes("java") (case-insensitive)
    ↓
Encontra ID 12 — "Desenvolvimento de APIs com Spring Boot"
    ↓
Formata saída Markdown com tabela + módulos inferidos + badges + lives
    ↓
Resposta exibida no chat
```

### Fluxo da MCP Tool `gerar_certificado`

```
Bob (ou cliente externo) → tools/call "gerar_certificado"
    com { nome_usuario: "João", tecnologia: "Java" }
    ↓
index.js recebe a chamada
    ↓
carregarDados() → lê trilhas_dio.json via fs.readFileSync
    ↓
buscarTrilhasPorTermo("Java") → [{ id: 12, nome: "...", ... }]
    ↓
gerarCodigoCertificado(12, "João", 2026) → "DIO-012-JOA-2026"
    ↓
Monta string do certificado ASCII
    ↓
return { content: [{ type: "text", text: certificado }] }
    ↓
Bob exibe o certificado no chat
```

---

## Segurança e Autenticação

### Modo atual (desenvolvimento local)

- Transporte: **stdio** — o servidor roda como processo filho do Bob, sem exposição de rede.
- Autenticação: **não necessária** — acesso restrito ao processo local.

### Expansão para HTTPS remoto

Para expor o servidor via HTTP (SSO, API pública, CI/CD):

1. **Substituir** `StdioServerTransport` por `StreamableHTTPServerTransport` do SDK:

```typescript
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express from "express";

const app = express();
app.use(express.json());

// Middleware de autenticação por API Key
app.use((req, res, next) => {
  const apiKey = process.env["DIO_API_KEY"];
  if (apiKey && req.headers["authorization"] !== `Bearer ${apiKey}`) {
    res.status(401).json({ error: "Unauthorized" });
    return;
  }
  next();
});

const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined });
app.post("/mcp", (req, res) => transport.handleRequest(req, res, req.body));
await server.connect(transport);
app.listen(Number(process.env["MCP_HTTP_PORT"] || 3100));
```

2. **Registrar** no `.bob/mcp.json` com `url` em vez de `command`:

```json
{
  "mcpServers": {
    "dio-trilhas-remote": {
      "url": "https://seu-servidor.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:DIO_API_KEY}"
      }
    }
  }
}
```

### Expansão para SSO/OAuth 2.0

O MCP SDK suporta OAuth 2.0 através de um fluxo de autorização separado. O padrão recomendado:

1. Script separado `get-token.js` que inicia o fluxo OAuth e persiste o refresh token
2. O servidor troca o refresh token por access token em cada requisição
3. Nunca expor tokens em código-fonte ou logs

---

## Como Estender o Projeto

### Adicionar uma nova trilha ao JSON

Edite `dio_explore/data/trilhas_dio.json`:
1. Incremente `total_trilhas`
2. Adicione um novo objeto ao array `trilhas` com um `id` único
3. Todos os campos obrigatórios devem estar presentes

Execute os testes para garantir que o novo dado é válido:
```bash
python -X utf8 dio_explore/tests/test_trilhas_flow.py
```

### Adicionar um novo slash command

1. Crie `.bob/commands/meu-comando.md`
2. Adicione frontmatter YAML com `description:`
3. Use `$ARGUMENTS` para capturar os argumentos do usuário
4. Instruções no corpo do arquivo guiam o LLM

### Adicionar uma nova tool ao MCP Server

1. Edite `dio_explore/mcp/src/index.ts`
2. Adicione um `server.registerTool("nome", { description, inputSchema }, handler)`
3. Reconstrua: `cd dio_explore/mcp && npm run build`
4. O Bob recarrega o servidor automaticamente

### Adicionar novos testes

Edite `dio_explore/tests/test_trilhas_flow.py`:
1. Crie uma nova classe `unittest.TestCase` ou adicione métodos às existentes
2. Todo método `test_*` é executado automaticamente
3. Adicione a nova suite ao `rodar_testes_e_gravar()` em `suites`

---

## Referências

| Recurso | URL |
|---|---|
| IBM Bob Documentation | https://ibm.com/docs/bob |
| MCP SDK (npm) | https://www.npmjs.com/package/@modelcontextprotocol/sdk |
| MCP Protocol Spec | https://modelcontextprotocol.io |
| DIO Platform | https://web.dio.me |
| Zod (validation) | https://zod.dev |
| Python unittest | https://docs.python.org/3/library/unittest.html |
