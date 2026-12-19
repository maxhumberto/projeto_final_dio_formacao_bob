# 🧪 Guia de Testes Unitários

> Como rodar, interpretar, estender e manter a suíte de testes do projeto DIO Trilhas.

---

## Sumário

- [Visão Geral](#visão-geral)
- [Como Executar](#como-executar)
- [Estrutura da Suíte](#estrutura-da-suíte)
- [Relatório de Resultados](#relatório-de-resultados)
- [Funções Testadas](#funções-testadas)
- [Como Adicionar Novos Testes](#como-adicionar-novos-testes)
- [Métricas de Qualidade](#métricas-de-qualidade)
- [Integração com CI/CD](#integração-com-cicd)
- [Insights sobre Teste de Slash Commands e MCP](#insights-sobre-teste-de-slash-commands-e-mcp)

---

## Visão Geral

| Item | Valor |
|---|---|
| Framework | Python `unittest` (stdlib — sem dependências externas) |
| Arquivo principal | `dio_explore/tests/test_trilhas_flow.py` |
| Total de testes | 41 |
| Cobertura obtida | **100%** (meta: ≥ 70%) |
| Duração típica | < 0.1 segundos |
| Saída gravada | `dio_explore/tests/results/relatorio_testes_YYYYMMDD_HHMMSS.txt` |

---

## Como Executar

### Execução completa (recomendado)

```bash
python -X utf8 dio_explore/tests/test_trilhas_flow.py
```

A flag `-X utf8` é necessária no Windows para garantir que emojis e caracteres especiais do relatório sejam gravados corretamente.

### Executar uma suite específica

```bash
python -X utf8 -m unittest dio_explore.tests.test_trilhas_flow.TestComandoTrilha -v
```

### Executar um teste específico

```bash
python -X utf8 -m unittest dio_explore.tests.test_trilhas_flow.TestComandoCertificado.test_codigo_certificado_formato_correto -v
```

### Saída esperada no terminal

```
  Cobertura: 100.0%  |  ✅ APROVADO
  Relatorio: C:\...\dio_explore\tests\results\relatorio_testes_20261219_010000.txt
```

---

## Estrutura da Suíte

```
test_trilhas_flow.py
├── Helpers (funções auxiliares que simulam a lógica dos slash commands)
│   ├── carregar_trilhas()
│   ├── buscar_trilha_por_tecnologia()
│   ├── gerar_codigo_certificado()
│   ├── formatar_plano_estudos()
│   └── formatar_certificado()
│
├── TestInfrastrutura          (10 testes)
├── TestComandoTrilha           (14 testes)
├── TestComandoDesafio          (7 testes)
├── TestComandoCertificado      (10 testes)
│
└── rodar_testes_e_gravar()    (runner + gerador de relatório TXT)
```

---

## Estrutura da Suíte — Detalhamento

### Suite 1 — `TestInfrastrutura` (10 testes)

Verifica a existência e integridade dos arquivos do projeto:

| Teste | O que verifica |
|---|---|
| `test_data_file_existe` | `trilhas_dio.json` existe em disco |
| `test_data_file_e_json_valido` | Arquivo é JSON parseável |
| `test_estrutura_raiz_do_json` | Chaves `plataforma`, `url`, `total_trilhas`, `trilhas` presentes |
| `test_total_trilhas_coerente` | `total_trilhas == len(trilhas)` |
| `test_comando_trilha_existe` | `.bob/commands/trilha.md` existe |
| `test_comando_desafio_existe` | `.bob/commands/desafio.md` existe |
| `test_comando_certificado_existe` | `.bob/commands/certificado.md` existe |
| `test_comando_trilha_tem_frontmatter` | `trilha.md` contém `description:` |
| `test_comando_desafio_tem_frontmatter` | `desafio.md` contém `description:` |
| `test_comando_certificado_tem_frontmatter` | `certificado.md` contém `description:` |

---

### Suite 2 — `TestComandoTrilha` (14 testes)

Valida a lógica de busca e formatação do comando `/trilha`, focado em **Java**:

| Teste | O que verifica |
|---|---|
| `test_busca_java_retorna_resultados` | Busca "Java" retorna ≥ 1 resultado |
| `test_trilha_java_encontrada` | Existe trilha com `tecnologia` contendo "Java" |
| `test_trilha_java_campos_obrigatorios` | Todos os 13 campos obrigatórios presentes |
| `test_trilha_java_tem_badges` | `badges_disponiveis` não vazio |
| `test_trilha_java_tem_lives` | `lives_ao_vivo` não vazio |
| `test_trilha_java_carga_horaria_positiva` | `carga_horaria_total_horas > 0` |
| `test_trilha_java_xp_positivo` | `xp_total > 0` |
| `test_trilha_java_certificado_habilitado` | `certificado == True` |
| `test_plano_estudos_contem_nome` | Saída formatada contém o nome da trilha |
| `test_plano_estudos_contem_tecnologia` | Saída contém "Java" |
| `test_plano_estudos_contem_secao_badges` | Saída contém seção "Badges" |
| `test_plano_estudos_contem_secao_lives` | Saída contém seção "Lives" |
| `test_busca_case_insensitive` | "java", "JAVA", "Java" retornam mesma quantidade |
| `test_busca_tecnologia_inexistente_retorna_vazio` | "CobolZXW99" retorna `[]` |

---

### Suite 3 — `TestComandoDesafio` (7 testes)

Valida pré-condições para geração de desafios em Java Intermediário:

| Teste | O que verifica |
|---|---|
| `test_trilha_java_esta_disponivel_para_desafio` | Trilha Java existe (pré-condição) |
| `test_desafio_nivel_intermediario` | Nível da trilha é "Intermediário" |
| `test_desafio_xp_coerente_com_nivel` | XP entre 4000 e 10000 (Intermediário) |
| `test_desafio_badge_epico_ou_raro_disponivel` | Há badge rara/épica para recompensar |
| `test_arquivo_comando_desafio_tem_placeholder_arguments` | `desafio.md` usa `$ARGUMENTS` |
| `test_arquivo_comando_desafio_tem_secao_enunciado` | Contém seção "Enunciado" |
| `test_arquivo_comando_desafio_tem_casos_de_teste` | Contém seção "Casos de Teste" |

---

### Suite 4 — `TestComandoCertificado` (10 testes)

Valida a geração de certificados para "Humberto Silva" na trilha Java:

| Teste | O que verifica |
|---|---|
| `test_certificado_contem_nome_aluno` | Nome em maiúsculo presente no output |
| `test_certificado_contem_nome_trilha` | Nome da trilha no certificado |
| `test_certificado_contem_codigo_unico` | Padrão `DIO-\d{3}-[A-Z]{3}-\d{4}` via regex |
| `test_codigo_certificado_formato_correto` | `DIO-012-HUM-2026` para Humberto Silva |
| `test_codigo_certificado_nome_curto` | Nome "Al" → `DIO-001-AL-2026` (robustez) |
| `test_certificado_contem_carga_horaria` | Horas da trilha no texto |
| `test_certificado_contem_xp` | XP total no texto |
| `test_certificado_contem_data_emissao` | Ano atual no texto |
| `test_arquivo_comando_certificado_tem_placeholder_arguments` | `certificado.md` usa `$ARGUMENTS` |
| `test_arquivo_comando_certificado_tem_estrutura_ascii` | Contém `╔══` (caixa ASCII) |

---

## Relatório de Resultados

Cada execução gera um arquivo TXT datado em `dio_explore/tests/results/`.

**Exemplo de relatório:**
```
======================================================================
  RELATÓRIO DE TESTES UNITÁRIOS — DIO Slash Commands
  Projeto: projeto_final_dio_formacao_bob
======================================================================
  Data/Hora início : 19/12/2026 01:09:54
  Duração          : 0.015s
======================================================================

  RESULTADO GERAL
  Total de testes  : 41
  Passou           : 41
  Falhou           : 0
  Cobertura        : 100.0%
  Status           : ✅ APROVADO

======================================================================
  SUITE 1 — Infraestrutura / Arquivos do Projeto
  ─────────────────────────────────────────────────────────────────
  [✔] PASS   test_data_file_existe
  [✔] PASS   test_data_file_e_json_valido
  ...
  Subtotal: 10/10 aprovados
```

---

## Funções Testadas

As funções auxiliares em `test_trilhas_flow.py` simulam **exatamente** a mesma lógica que o LLM executa quando processa os slash commands. Testar essas funções garante que a **fonte de dados e a lógica de negócio** estão corretas, independentemente do modelo de linguagem.

| Função | Testada em | O que faz |
|---|---|---|
| `carregar_trilhas()` | TestInfrastrutura | Lê e parseia o JSON |
| `buscar_trilha_por_tecnologia(termo)` | TestComandoTrilha | Filtra trilhas case-insensitive |
| `gerar_codigo_certificado(id, nome, ano)` | TestComandoCertificado | Formata `DIO-012-HUM-2026` |
| `formatar_plano_estudos(trilha)` | TestComandoTrilha | Monta Markdown do plano |
| `formatar_certificado(nome, trilha)` | TestComandoCertificado | Monta caixa ASCII |

---

## Como Adicionar Novos Testes

### 1. Adicionar um teste a uma suite existente

```python
class TestComandoTrilha(unittest.TestCase):

    # ... testes existentes ...

    def test_trilha_java_tem_promocoes(self):
        """A trilha Java deve ter ao menos 1 promoção ativa."""
        self.assertGreater(len(self.trilha_java["promocoes"]), 0)
```

### 2. Criar uma nova suite

```python
class TestComandoMinhaNovaFeature(unittest.TestCase):

    def setUp(self):
        # configuração executada antes de cada teste
        self.dados = carregar_trilhas()

    def test_exemplo(self):
        """Descrição do que este teste verifica."""
        self.assertEqual(1, 1)  # substitua com asserção real
```

### 3. Registrar a nova suite no runner

No final de `test_trilhas_flow.py`, dentro de `rodar_testes_e_gravar()`:

```python
suites = [
    unittest.TestLoader().loadTestsFromTestCase(TestInfrastrutura),
    unittest.TestLoader().loadTestsFromTestCase(TestComandoTrilha),
    unittest.TestLoader().loadTestsFromTestCase(TestComandoDesafio),
    unittest.TestLoader().loadTestsFromTestCase(TestComandoCertificado),
    unittest.TestLoader().loadTestsFromTestCase(TestComandoMinhaNovaFeature),  # ← adicione aqui
]
```

Também adicione a nova suite ao dicionário `suites_map` para aparecer no relatório segmentado.

---

## Métricas de Qualidade

A cobertura é calculada como:

```
cobertura = (testes que passaram / total de testes) × 100
```

> **Nota:** Esta é uma cobertura de **aprovação de testes**, não cobertura de linhas de código (branch coverage). Para cobertura de linhas, integre com `coverage.py`.

### Usando `coverage.py`

```bash
pip install coverage
python -X utf8 -m coverage run dio_explore/tests/test_trilhas_flow.py
python -m coverage report
python -m coverage html  # gera relatório HTML em htmlcov/
```

### Meta de qualidade

| Métrica | Meta | Atual |
|---|---|---|
| Testes aprovados | ≥ 70% | ✅ 100% |
| Nenhum erro (ERROR) | 0 | ✅ 0 |
| Duração máxima | < 5s | ✅ 0.015s |

---

## Integração com CI/CD

Para rodar os testes automaticamente em um pipeline GitHub Actions:

```yaml
# .github/workflows/tests.yml
name: DIO Trilhas — Testes Unitários

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.13"

      - name: Run tests
        run: python -X utf8 dio_explore/tests/test_trilhas_flow.py

      - name: Upload test report
        uses: actions/upload-artifact@v4
        with:
          name: relatorio-testes
          path: dio_explore/tests/results/
```

---

## Insights sobre Teste de Slash Commands e MCP

### Por que testar slash commands com Python?

Os slash commands são prompts em Markdown — não têm código executável diretamente testável. A estratégia deste projeto é:

1. **Extrair a lógica de negócio** para funções Python puras (helpers em `test_trilhas_flow.py`)
2. **Testar essas funções** com `unittest`
3. **Testar os arquivos de comando** (existência, frontmatter, estrutura do prompt)

Isso garante que **os dados e a lógica estão corretos** mesmo sem executar o LLM.

### O que NÃO é testado (e por quê)

| O que não é testado | Por quê |
|---|---|
| A qualidade da resposta do LLM | Não-determinístico; requer avaliação humana |
| O Bob em si | É um produto IBM — tem seus próprios testes |
| A formatação visual exata | Depende do renderizador Markdown |

### Estratégia de teste para MCP Tools

Para testar as tools do MCP Server sem subir o servidor completo, crie um `test_mcp.py` separado que importe as funções auxiliares diretamente do `build/index.js` ou recrie a lógica em Python. O padrão é o mesmo:

1. Testar funções puras (parse, format, busca)
2. Testar esquemas de entrada com Zod mocks
3. Testar casos de erro (trilha não encontrada, dados inválidos)
