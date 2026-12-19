# 🤝 Guia do Contribuidor — DIO Trilhas + IBM Bob

> Para futuros profissionais que vão aprender, estender e evoluir este projeto.  
> Leia com atenção — cada seção contém insights práticos de quem construiu isso do zero.

---

## Sumário

- [Bem-vindo](#bem-vindo)
- [Pré-requisitos para contribuir](#pré-requisitos-para-contribuir)
- [Configurando o ambiente](#configurando-o-ambiente)
- [Estrutura de pastas e responsabilidades](#estrutura-de-pastas-e-responsabilidades)
- [Padrões de código](#padrões-de-código)
- [Fluxo de contribuição (Git)](#fluxo-de-contribuição-git)
- [O que você pode fazer neste projeto](#o-que-você-pode-fazer-neste-projeto)
- [Lições aprendidas — Insights reais](#lições-aprendidas--insights-reais)
- [Perguntas frequentes de aprendizes](#perguntas-frequentes-de-aprendizes)
- [Recursos de estudo recomendados](#recursos-de-estudo-recomendados)

---

## Bem-vindo

Este projeto foi construído como **projeto final da Formação IBM Bob na DIO**. Ele é propositalmente um projeto educativo — cada decisão técnica foi tomada pensando em quem vai ler, aprender e evoluir o código depois.

Se você chegou aqui para:
- 📖 **Aprender** como usar o IBM Bob em projetos reais → comece pelo [`README.md`](../README.md)
- 🔌 **Entender o MCP Server** → leia [`docs/TECHNICAL.md`](TECHNICAL.md)
- ⚡ **Estudar os slash commands** → leia [`docs/SLASH_COMMANDS.md`](SLASH_COMMANDS.md)
- 🧪 **Entender os testes** → leia [`docs/TESTS.md`](TESTS.md)
- 🤝 **Contribuir com código** → continue lendo este arquivo

---

## Pré-requisitos para Contribuir

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| **Git** | Versionamento | https://git-scm.com |
| **Node.js 18+** | MCP Server (TypeScript) | https://nodejs.org |
| **Python 3.10+** | Testes unitários | https://python.org |
| **IBM Bob** | Testar slash commands | https://ibm.com/docs/bob |
| **VS Code** (opcional) | Edição de código | https://code.visualstudio.com |

---

## Configurando o Ambiente

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/projeto_final_dio_formacao_bob.git
cd projeto_final_dio_formacao_bob

# 2. Instale as dependências do MCP Server
cd dio_explore/mcp
npm install
npm run build
cd ../..

# 3. Verifique que os testes passam
python -X utf8 dio_explore/tests/test_trilhas_flow.py

# 4. Abra no Bob (se usar o IBM Bob IDE)
# File > Open Folder > selecione projeto_final_dio_formacao_bob
```

**Verificação rápida de saúde:**
```bash
# Deve imprimir: Cobertura: 100.0%  |  ✅ APROVADO
python -X utf8 dio_explore/tests/test_trilhas_flow.py

# Deve imprimir a versão do Node
node --version

# Deve imprimir o JSON de resposta MCP
echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1"}}}' | node dio_explore/mcp/build/index.js
```

---

## Estrutura de Pastas e Responsabilidades

Cada pasta tem um **dono claro** e uma **responsabilidade única**:

| Pasta/Arquivo | Responsabilidade | Quem modifica |
|---|---|---|
| `.bob/commands/` | Slash commands do Bob | Quem cria novos comandos de chat |
| `.bob/mcp.json` | Registro do servidor MCP | Quem adiciona/configura servidores |
| `dio_explore/data/` | Fonte de verdade das trilhas | Quem atualiza o catálogo de trilhas |
| `dio_explore/mcp/src/` | Lógica do servidor MCP | Desenvolvedor TypeScript/Node.js |
| `dio_explore/mcp/build/` | Saída compilada (não editar) | Gerado por `npm run build` |
| `dio_explore/tests/` | Testes e relatórios | Quem adiciona funcionalidades |
| `dio_explore/docs/` | Documentação técnica | Quem documenta novas features |

**Regra de ouro:** Se você alterar `trilhas_dio.json`, rode os testes. Se alterar `mcp/src/`, faça o build. Se criar um novo slash command, atualize `docs/SLASH_COMMANDS.md`.

---

## Padrões de Código

### TypeScript (MCP Server)

```typescript
// ✅ Bom — tipos explícitos, error handling com isError
server.registerTool("minha_tool", {
  description: "O que esta ferramenta faz, em 1 linha",
  inputSchema: z.object({
    parametro: z.string().describe("O que é este parâmetro"),
  }),
}, async ({ parametro }) => {
  try {
    const resultado = fazAlgo(parametro);
    return { content: [{ type: "text" as const, text: resultado }] };
  } catch (err) {
    return {
      content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
      isError: true,
    };
  }
});

// ❌ Ruim — sem tipos, sem error handling, console.log (corrompe stdio)
server.registerTool("minha_tool", {}, async (args) => {
  console.log("chamado"); // NUNCA use console.log — use console.error
  return { content: [{ type: "text", text: fazAlgo(args.parametro) }] };
});
```

**Regras TypeScript:**
- Sempre `"text" as const` no campo `type` do content
- Nunca `console.log` — use `console.error` para logs do servidor
- Todos os erros retornam `isError: true` com mensagem descritiva
- Rebuilde sempre: `cd dio_explore/mcp && npm run build`

### Python (Testes)

```python
# ✅ Bom — docstring, asserção específica, isolado
def test_codigo_certificado_formato_correto(self):
    """gerar_codigo_certificado deve retornar string no formato DIO-XXX-YYY-AAAA."""
    codigo = gerar_codigo_certificado(12, "Humberto Silva", 2026)
    self.assertEqual(codigo, "DIO-012-HUM-2026")

# ❌ Ruim — sem docstring, asserção vaga, dependência de estado externo
def test_certificado(self):
    result = gerar_codigo_certificado(12, "Humberto", 2026)
    self.assertTrue(result)  # passa mesmo se result = "lixo"
```

**Regras Python:**
- Todo método `test_*` deve ter docstring explicando o que verifica
- Use asserções específicas (`assertEqual`, `assertIn`, `assertRegex`)
- `setUp()` para estado compartilhado — não repita código de inicialização

### Markdown (Slash Commands e Docs)

```markdown
<!-- ✅ Bom — frontmatter presente, $ARGUMENTS explicado, formato de saída definido -->
---
description: Uma linha clara explicando o que o comando faz.
---

O usuário quer X. Os argumentos fornecidos são: **$ARGUMENTS**

Interprete `$ARGUMENTS` como: `{campo1} {campo2}` (ex: `Valor1 Valor2`).
Se não fornecido, use o padrão **Y**.

Siga estes passos:
1. ...
2. ...

Formato de saída:
...
```

---

## Fluxo de Contribuição (Git)

```bash
# 1. Crie uma branch descritiva
git checkout -b feat/novo-comando-quiz

# 2. Faça as alterações
# ... edite arquivos ...

# 3. Rode os testes
python -X utf8 dio_explore/tests/test_trilhas_flow.py

# 4. Rebuilde o MCP Server (se alterou algo em mcp/src/)
cd dio_explore/mcp && npm run build && cd ../..

# 5. Commit com mensagem descritiva
git add .
git commit -m "feat: adiciona slash command /quiz para perguntas sobre a trilha"

# 6. Push e abra um Pull Request
git push origin feat/novo-comando-quiz
```

### Convenção de commits

| Prefixo | Uso |
|---|---|
| `feat:` | Nova funcionalidade |
| `fix:` | Correção de bug |
| `docs:` | Apenas documentação |
| `test:` | Adiciona ou corrige testes |
| `chore:` | Manutenção (deps, build, etc.) |
| `refactor:` | Refatoração sem mudança de comportamento |

---

## O Que Você Pode Fazer Neste Projeto

### Nível 1 — Exploração (sem código)

- [ ] Teste todos os slash commands com tecnologias diferentes
- [ ] Adicione uma nova trilha ao `trilhas_dio.json`
- [ ] Leia todos os documentos em `dio_explore/docs/`
- [ ] Rode os testes e leia o relatório gerado

### Nível 2 — Extensão (pouco código)

- [ ] Crie um novo slash command `/quiz <tecnologia>` que gera 5 perguntas de múltipla escolha
- [ ] Crie `/roadmap <tecnologia>` que gera um plano de 30/60/90 dias
- [ ] Adicione um teste para cada campo novo que você adicionar ao JSON
- [ ] Adicione uma tool MCP `buscar_por_nivel` que filtra trilhas pelo nível

### Nível 3 — Evolução (código real)

- [ ] Implemente o transporte HTTP no MCP Server (substitua `StdioServerTransport` por `StreamableHTTPServerTransport`)
- [ ] Adicione autenticação por API Key ao modo HTTP
- [ ] Crie um script `migrate_trilhas.py` que valida o JSON contra um schema JSON Schema
- [ ] Publique o MCP Server no npm como pacote reutilizável
- [ ] Configure o GitHub Actions para rodar os testes automaticamente

---

## Lições Aprendidas — Insights Reais

Estas são observações diretas do processo de construção deste projeto com o IBM Bob:

### 1. Prompts iterativos > prompts perfeitos de primeira

Nenhum dos slash commands ficou certo na primeira tentativa. O processo foi:
1. Pedir ao Bob um rascunho
2. Testar com `/trilha Python`
3. Ajustar o prompt para cobrir casos que faltaram
4. Repetir

**Insight:** Não existe prompt perfeito — existe prompt que você refinou com feedback real.

### 2. Separar a fonte de verdade dos prompts foi decisivo

Colocar os dados em `trilhas_dio.json` e referenciar o arquivo no prompt (em vez de embutir dados no prompt) criou um sistema onde:
- Atualizar trilhas não exige tocar nos prompts
- Os mesmos dados servem para slash commands E para o MCP Server
- Os testes podem verificar os dados independentemente

**Insight:** Dados em arquivos + prompts que referenciam arquivos = sistema sustentável.

### 3. O MCP Server não é redundante com os slash commands

São camadas diferentes para propósitos diferentes:
- **Slash commands** — interface humana no chat, mediada pelo LLM
- **MCP Server** — interface programática, determinística, integrável com sistemas externos

**Insight:** Construa as duas camadas se quiser que humanos E máquinas usem seu produto.

### 4. Testes de prompt são indiretos — e isso é ok

Não dá para testar um prompt como se testa uma função. O que você pode testar é:
- A estrutura do arquivo de comando (frontmatter, $ARGUMENTS, seções)
- A lógica de negócio que o LLM vai executar (extraída para funções Python)
- Os dados que alimentam o comando (o JSON)

**Insight:** Teste a lógica extraível. Avalie a saída do LLM manualmente.

### 5. `console.error` para logs de servidor MCP é obrigatório

Qualquer `console.log` em um MCP Server com transporte stdio vai corromper o protocolo JSON-RPC. Descobrimos isso na prática — o servidor compilava mas o Bob não conseguia se conectar.

**Insight:** Stdout é do protocolo. Stderr é seu. Nunca misture os dois.

### 6. O Bob é um par de programação, não um gerador de código

O Bob foi mais útil quando:
- Recebeu contexto completo ("este projeto tem esta estrutura, aqui estão os dados")
- Foi questionado sobre decisões ("por que Node16 no tsconfig em vez de ESNext?")
- Teve erros apontados diretamente ("o build falhou com esse erro, o que fazer?")

Do que quando:
- Recebeu pedidos vagos ("faça um MCP Server")
- Não recebeu feedback sobre o que estava errado

**Insight:** Trate o Bob como um desenvolvedor sênior em pair programming — dê contexto, dê feedback, questione as decisões.

---

## Perguntas Frequentes de Aprendizes

**P: Preciso saber TypeScript para contribuir?**  
R: Para o MCP Server, sim. Para slash commands e testes Python, não. Comece pelo que você sabe.

**P: Como o Bob sabe qual arquivo ler quando uso `/trilha`?**  
R: O Bob tem acesso às ferramentas de leitura de arquivo do workspace. O prompt instrui o LLM a ler `dio_explore/data/trilhas_dio.json` — o LLM usa essa ferramenta automaticamente.

**P: Posso usar este projeto como base para meu próprio projeto final DIO?**  
R: Sim! Faça um fork, troque os dados (substitua `trilhas_dio.json` pelo seu domínio), adapte os slash commands para seu caso de uso, e construa sobre esta base.

**P: O MCP Server funciona sem o Bob?**  
R: Sim. Qualquer cliente MCP pode se conectar (outros agentes de IA, ferramentas CLI, pipelines CI/CD). O protocolo é aberto.

**P: Como adiciono autenticação ao MCP Server?**  
R: Configure `DIO_API_KEY` no ambiente, implemente o middleware Express verificando o header `Authorization: Bearer <key>`, e troque para `StreamableHTTPServerTransport`. Veja `docs/TECHNICAL.md` para o exemplo de código.

**P: O que acontece se `trilhas_dio.json` tiver um erro de sintaxe?**  
R: `carregarDados()` lança um erro com mensagem clara. Os testes da Suite 1 vão falhar em `test_data_file_e_json_valido`. Corrija o JSON e rode os testes novamente.

---

## Recursos de Estudo Recomendados

### IBM Bob
- [Documentação oficial do Bob](https://ibm.com/docs/bob)
- [Slash Commands no Bob](https://ibm.com/docs/bob/slash-commands)
- [Configurando MCP Servers no Bob](https://ibm.com/docs/bob/mcp)

### Model Context Protocol
- [Especificação MCP](https://modelcontextprotocol.io)
- [SDK TypeScript/Python](https://github.com/modelcontextprotocol/typescript-sdk)
- [Servidores MCP da comunidade](https://github.com/modelcontextprotocol/servers)

### TypeScript/Node.js
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/)
- [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices)
- [Zod documentation](https://zod.dev)

### Python / Testes
- [Python unittest](https://docs.python.org/3/library/unittest.html)
- [coverage.py](https://coverage.readthedocs.io)

### DIO Platform
- [DIO — Digital Innovation One](https://web.dio.me)
- [Formação IBM Bob na DIO](https://web.dio.me/track)

---

> Construído com ❤️ durante a **Formação IBM Bob** na DIO.  
> Se este projeto te ajudou, dê uma ⭐ no repositório e compartilhe com a comunidade!
