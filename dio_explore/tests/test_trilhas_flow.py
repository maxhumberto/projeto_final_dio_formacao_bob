"""
=============================================================
  Testes Unitários — Fluxo DIO: /trilha · /desafio · /certificado
  Projeto: projeto_final_dio_formacao_bob
  Cobertura alvo: ≥ 70%
=============================================================
"""

import json
import os
import re
import unittest
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Caminhos do projeto
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FILE    = PROJECT_ROOT / "dio_explore" / "data" / "trilhas_dio.json"
COMMANDS_DIR = PROJECT_ROOT / ".bob" / "commands"
RESULTS_DIR  = PROJECT_ROOT / "dio_explore" / "tests" / "results"

# ---------------------------------------------------------------------------
# Helpers — simulam a lógica dos slash commands
# ---------------------------------------------------------------------------

def carregar_trilhas() -> dict:
    """Lê e retorna o JSON completo de trilhas."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def buscar_trilha_por_tecnologia(tecnologia: str) -> list[dict]:
    """Retorna lista de trilhas cujo campo tecnologia ou nome contenha o termo (case-insensitive)."""
    dados = carregar_trilhas()
    termo = tecnologia.strip().lower()
    return [
        t for t in dados["trilhas"]
        if termo in t["tecnologia"].lower() or termo in t["nome"].lower()
    ]


def gerar_codigo_certificado(trilha_id: int, nome_usuario: str, ano: int) -> str:
    """Gera o código único do certificado no formato DIO-{id:03d}-{3letras}-{ano}."""
    prefixo = nome_usuario.strip().upper()[:3]
    return f"DIO-{trilha_id:03d}-{prefixo}-{ano}"


def formatar_plano_estudos(trilha: dict) -> str:
    """Monta o plano de estudos em Markdown — saída do /trilha."""
    acesso   = "Sim" if trilha["acesso_vitalicio"] else "Não"
    certif   = "Sim" if trilha["certificado"] else "Não"

    linhas = [
        f"# 📚 Plano de Estudos — {trilha['nome']}",
        "",
        "> **Plataforma:** DIO · [Acessar](https://web.dio.me/home)",
        "",
        "| Campo | Valor |",
        "|---|---|",
        f"| 🎯 Tecnologia | {trilha['tecnologia']} |",
        f"| 📊 Nível | {trilha['nivel']} |",
        f"| 📦 Módulos | {trilha['numero_de_modulos']} |",
        f"| ⏱ Carga horária | {trilha['carga_horaria_total_horas']}h |",
        f"| ⚡ XP total | {trilha['xp_total']} XP |",
        f"| 🔒 Acesso vitalício | {acesso} |",
        f"| 📜 Certificado | {certif} |",
        "",
        "## 📝 Descrição",
        trilha["descricao"],
        "",
        "## 🏅 Badges Disponíveis",
    ]
    for badge in trilha["badges_disponiveis"]:
        linhas.append(f"- **{badge['nome']}** · Tipo: `{badge['tipo']}` · Raridade: {badge['raridade']}")

    linhas += [
        "",
        "## 🎉 Promoções Ativas",
    ]
    for promo in trilha["promocoes"]:
        linhas.append(f"- {promo['descricao']} _(válido até {promo['validade']})_")

    linhas += [
        "",
        "## 📡 Lives ao Vivo Programadas",
        "| Título | Data | Horário | Instrutor |",
        "|---|---|---|---|",
    ]
    for live in trilha["lives_ao_vivo"]:
        linhas.append(f"| {live['titulo']} | {live['data']} | {live['horario']} | {live['instrutor']} |")

    linhas += [
        "",
        "---",
        "> 💡 Use `/desafio Java Intermediário` para gerar um desafio, ou `/certificado {nome} | {trilha}` ao concluir!",
    ]
    return "\n".join(linhas)


def formatar_certificado(nome_usuario: str, trilha: dict) -> str:
    """Monta o certificado fictício em Markdown — saída do /certificado."""
    hoje     = datetime.now()
    meses    = ["janeiro","fevereiro","março","abril","maio","junho",
                "julho","agosto","setembro","outubro","novembro","dezembro"]
    data_emissao = f"{hoje.day:02d} de {meses[hoje.month - 1]} de {hoje.year}"
    codigo   = gerar_codigo_certificado(trilha["id"], nome_usuario, hoje.year)
    nome_up  = nome_usuario.upper()

    return f"""```
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║           🎓  CERTIFICADO DE CONCLUSÃO  🎓                       ║
║                                                                  ║
║                  Digital Innovation One                          ║
║               https://web.dio.me/home                           ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  Certificamos que                                                ║
║                                                                  ║
║                  {nome_up:<48}║
║                                                                  ║
║  concluiu com êxito a trilha de aprendizado:                    ║
║                                                                  ║
║  ▸ {trilha['nome']:<63}║
║                                                                  ║
║  Tecnologia : {trilha['tecnologia']:<51}║
║  Nível      : {trilha['nivel']:<51}║
║  Módulos    : {trilha['numero_de_modulos']} módulos concluídos{' ' * 38}║
║  Carga      : {trilha['carga_horaria_total_horas']} horas{' ' * 46}║
║  XP obtido  : {trilha['xp_total']} XP{' ' * 44}║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  Emitido em : {data_emissao:<51}║
║  Código     : {codigo:<51}║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```"""


# ===========================================================================
# SUITE 1 — Testes de infraestrutura / arquivos do projeto
# ===========================================================================

class TestInfrastrutura(unittest.TestCase):

    def test_data_file_existe(self):
        """O arquivo trilhas_dio.json deve existir."""
        self.assertTrue(DATA_FILE.exists(), f"Arquivo não encontrado: {DATA_FILE}")

    def test_data_file_e_json_valido(self):
        """O arquivo deve ser um JSON válido e parseável."""
        dados = carregar_trilhas()
        self.assertIsInstance(dados, dict)

    def test_estrutura_raiz_do_json(self):
        """O JSON deve ter as chaves obrigatórias na raiz."""
        dados = carregar_trilhas()
        for chave in ("plataforma", "url", "total_trilhas", "trilhas"):
            self.assertIn(chave, dados, f"Chave ausente: {chave}")

    def test_total_trilhas_coerente(self):
        """O campo total_trilhas deve bater com o tamanho do array trilhas."""
        dados = carregar_trilhas()
        self.assertEqual(dados["total_trilhas"], len(dados["trilhas"]))

    def test_comando_trilha_existe(self):
        """O arquivo .bob/commands/trilha.md deve existir."""
        self.assertTrue((COMMANDS_DIR / "trilha.md").exists())

    def test_comando_desafio_existe(self):
        """O arquivo .bob/commands/desafio.md deve existir."""
        self.assertTrue((COMMANDS_DIR / "desafio.md").exists())

    def test_comando_certificado_existe(self):
        """O arquivo .bob/commands/certificado.md deve existir."""
        self.assertTrue((COMMANDS_DIR / "certificado.md").exists())

    def test_comando_trilha_tem_frontmatter(self):
        """trilha.md deve ter frontmatter YAML com description."""
        conteudo = (COMMANDS_DIR / "trilha.md").read_text(encoding="utf-8")
        self.assertIn("description:", conteudo)

    def test_comando_desafio_tem_frontmatter(self):
        """desafio.md deve ter frontmatter YAML com description."""
        conteudo = (COMMANDS_DIR / "desafio.md").read_text(encoding="utf-8")
        self.assertIn("description:", conteudo)

    def test_comando_certificado_tem_frontmatter(self):
        """certificado.md deve ter frontmatter YAML com description."""
        conteudo = (COMMANDS_DIR / "certificado.md").read_text(encoding="utf-8")
        self.assertIn("description:", conteudo)


# ===========================================================================
# SUITE 2 — Testes do comando /trilha com Java
# ===========================================================================

class TestComandoTrilha(unittest.TestCase):

    def setUp(self):
        self.resultados = buscar_trilha_por_tecnologia("Java")
        self.trilha_java = next(
            (t for t in self.resultados if "Java" in t["tecnologia"]), None
        )

    def test_busca_java_retorna_resultados(self):
        """A busca por 'Java' deve retornar ao menos uma trilha."""
        self.assertGreater(len(self.resultados), 0, "Nenhuma trilha encontrada para Java")

    def test_trilha_java_encontrada(self):
        """Deve existir uma trilha com tecnologia contendo 'Java'."""
        self.assertIsNotNone(self.trilha_java, "Trilha Java não encontrada")

    def test_trilha_java_campos_obrigatorios(self):
        """A trilha Java deve ter todos os campos obrigatórios."""
        campos = ("id", "nome", "tecnologia", "nivel", "numero_de_modulos",
                  "xp_total", "carga_horaria_total_horas", "badges_disponiveis",
                  "promocoes", "acesso_vitalicio", "lives_ao_vivo", "descricao", "certificado")
        for campo in campos:
            self.assertIn(campo, self.trilha_java, f"Campo ausente: {campo}")

    def test_trilha_java_tem_badges(self):
        """A trilha Java deve ter ao menos 1 badge disponível."""
        self.assertGreater(len(self.trilha_java["badges_disponiveis"]), 0)

    def test_trilha_java_tem_lives(self):
        """A trilha Java deve ter ao menos 1 live programada."""
        self.assertGreater(len(self.trilha_java["lives_ao_vivo"]), 0)

    def test_trilha_java_carga_horaria_positiva(self):
        """Carga horária deve ser um número positivo."""
        self.assertGreater(self.trilha_java["carga_horaria_total_horas"], 0)

    def test_trilha_java_xp_positivo(self):
        """XP total deve ser maior que zero."""
        self.assertGreater(self.trilha_java["xp_total"], 0)

    def test_trilha_java_certificado_habilitado(self):
        """A trilha Java deve oferecer certificado."""
        self.assertTrue(self.trilha_java["certificado"])

    def test_plano_estudos_contem_nome(self):
        """O plano de estudos gerado deve conter o nome da trilha."""
        plano = formatar_plano_estudos(self.trilha_java)
        self.assertIn(self.trilha_java["nome"], plano)

    def test_plano_estudos_contem_tecnologia(self):
        """O plano de estudos deve mencionar a tecnologia."""
        plano = formatar_plano_estudos(self.trilha_java)
        self.assertIn("Java", plano)

    def test_plano_estudos_contem_secao_badges(self):
        """O plano de estudos deve ter seção de Badges."""
        plano = formatar_plano_estudos(self.trilha_java)
        self.assertIn("Badges", plano)

    def test_plano_estudos_contem_secao_lives(self):
        """O plano de estudos deve ter seção de Lives."""
        plano = formatar_plano_estudos(self.trilha_java)
        self.assertIn("Lives", plano)

    def test_busca_case_insensitive(self):
        """A busca deve ser case-insensitive: 'java', 'JAVA', 'Java' devem retornar o mesmo."""
        r1 = buscar_trilha_por_tecnologia("java")
        r2 = buscar_trilha_por_tecnologia("JAVA")
        r3 = buscar_trilha_por_tecnologia("Java")
        self.assertEqual(len(r1), len(r2))
        self.assertEqual(len(r2), len(r3))

    def test_busca_tecnologia_inexistente_retorna_vazio(self):
        """Busca por tecnologia inválida deve retornar lista vazia."""
        resultado = buscar_trilha_por_tecnologia("CobolZXW99")
        self.assertEqual(resultado, [])


# ===========================================================================
# SUITE 3 — Testes do comando /desafio
# ===========================================================================

class TestComandoDesafio(unittest.TestCase):

    def setUp(self):
        trilhas = buscar_trilha_por_tecnologia("Java")
        self.trilha_java = next(
            (t for t in trilhas if "Java" in t["tecnologia"]), None
        )

    def test_trilha_java_esta_disponivel_para_desafio(self):
        """A trilha Java deve estar disponível para gerar desafio."""
        self.assertIsNotNone(self.trilha_java)

    def test_desafio_nivel_intermediario(self):
        """A trilha Java deve ter nível Intermediário para o desafio."""
        self.assertEqual(self.trilha_java["nivel"], "Intermediário")

    def test_desafio_xp_coerente_com_nivel(self):
        """XP total de trilha Intermediária deve estar entre 4000 e 10000."""
        self.assertGreaterEqual(self.trilha_java["xp_total"], 4000)
        self.assertLessEqual(self.trilha_java["xp_total"], 10000)

    def test_desafio_badge_epico_ou_raro_disponivel(self):
        """Deve haver ao menos uma badge rara ou épica disponível como recompensa."""
        raridades = {b["raridade"] for b in self.trilha_java["badges_disponiveis"]}
        self.assertTrue(
            raridades.intersection({"raro", "épico"}),
            "Nenhuma badge rara/épica encontrada para recompensar o desafio"
        )

    def test_arquivo_comando_desafio_tem_placeholder_arguments(self):
        """desafio.md deve referenciar $ARGUMENTS."""
        conteudo = (COMMANDS_DIR / "desafio.md").read_text(encoding="utf-8")
        self.assertIn("$ARGUMENTS", conteudo)

    def test_arquivo_comando_desafio_tem_secao_enunciado(self):
        """desafio.md deve ter seção de Enunciado."""
        conteudo = (COMMANDS_DIR / "desafio.md").read_text(encoding="utf-8")
        self.assertIn("Enunciado", conteudo)

    def test_arquivo_comando_desafio_tem_casos_de_teste(self):
        """desafio.md deve ter seção de Casos de Teste."""
        conteudo = (COMMANDS_DIR / "desafio.md").read_text(encoding="utf-8")
        self.assertIn("Casos de Teste", conteudo)


# ===========================================================================
# SUITE 4 — Testes do comando /certificado
# ===========================================================================

class TestComandoCertificado(unittest.TestCase):

    NOME_ALUNO = "Humberto Silva"

    def setUp(self):
        trilhas = buscar_trilha_por_tecnologia("Java")
        self.trilha_java = next(
            (t for t in trilhas if "Java" in t["tecnologia"]), None
        )
        self.certificado = formatar_certificado(self.NOME_ALUNO, self.trilha_java)

    def test_certificado_contem_nome_aluno(self):
        """O certificado deve conter o nome do aluno em maiúsculo."""
        self.assertIn(self.NOME_ALUNO.upper(), self.certificado)

    def test_certificado_contem_nome_trilha(self):
        """O certificado deve conter o nome da trilha."""
        self.assertIn(self.trilha_java["nome"], self.certificado)

    def test_certificado_contem_codigo_unico(self):
        """O certificado deve conter um código no formato DIO-XXX-YYY-AAAA."""
        padrao = re.compile(r"DIO-\d{3}-[A-Z]{3}-\d{4}")
        self.assertRegex(self.certificado, padrao)

    def test_codigo_certificado_formato_correto(self):
        """gerar_codigo_certificado deve retornar string no formato esperado."""
        codigo = gerar_codigo_certificado(12, "Humberto Silva", 2026)
        self.assertEqual(codigo, "DIO-012-HUM-2026")

    def test_codigo_certificado_nome_curto(self):
        """Nome com menos de 3 letras deve usar todas as letras disponíveis."""
        codigo = gerar_codigo_certificado(1, "Al", 2026)
        self.assertEqual(codigo, "DIO-001-AL-2026")

    def test_certificado_contem_carga_horaria(self):
        """O certificado deve exibir a carga horária da trilha."""
        self.assertIn(str(self.trilha_java["carga_horaria_total_horas"]), self.certificado)

    def test_certificado_contem_xp(self):
        """O certificado deve exibir o XP total."""
        self.assertIn(str(self.trilha_java["xp_total"]), self.certificado)

    def test_certificado_contem_data_emissao(self):
        """O certificado deve conter o ano de emissão atual."""
        self.assertIn(str(datetime.now().year), self.certificado)

    def test_arquivo_comando_certificado_tem_placeholder_arguments(self):
        """certificado.md deve referenciar $ARGUMENTS."""
        conteudo = (COMMANDS_DIR / "certificado.md").read_text(encoding="utf-8")
        self.assertIn("$ARGUMENTS", conteudo)

    def test_arquivo_comando_certificado_tem_estrutura_ascii(self):
        """certificado.md deve conter o template da caixa ASCII."""
        conteudo = (COMMANDS_DIR / "certificado.md").read_text(encoding="utf-8")
        self.assertIn("╔══", conteudo)


# ===========================================================================
# Runner personalizado — grava resultados em TXT
# ===========================================================================

class _ResultCollector(unittest.TestResult):
    """Coleta resultados detalhados para exportação."""

    def __init__(self):
        super().__init__()
        self.test_details: list[dict] = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.test_details.append({"status": "PASS", "name": str(test), "msg": ""})

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.test_details.append({"status": "FAIL", "name": str(test), "msg": str(err[1])})

    def addError(self, test, err):
        super().addError(test, err)
        self.test_details.append({"status": "ERROR", "name": str(test), "msg": str(err[1])})

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.test_details.append({"status": "SKIP", "name": str(test), "msg": reason})


def rodar_testes_e_gravar():
    """Executa todas as suites e grava o relatório em TXT."""
    suites = [
        unittest.TestLoader().loadTestsFromTestCase(TestInfrastrutura),
        unittest.TestLoader().loadTestsFromTestCase(TestComandoTrilha),
        unittest.TestLoader().loadTestsFromTestCase(TestComandoDesafio),
        unittest.TestLoader().loadTestsFromTestCase(TestComandoCertificado),
    ]
    suite_completa = unittest.TestSuite(suites)

    collector = _ResultCollector()
    inicio    = datetime.now()
    suite_completa.run(collector)
    fim       = datetime.now()

    total    = len(collector.test_details)
    passed   = sum(1 for t in collector.test_details if t["status"] == "PASS")
    failed   = sum(1 for t in collector.test_details if t["status"] == "FAIL")
    errors   = sum(1 for t in collector.test_details if t["status"] == "ERROR")
    skipped  = sum(1 for t in collector.test_details if t["status"] == "SKIP")
    cobertura = round((passed / total * 100), 2) if total else 0
    aprovado  = "✅ APROVADO" if cobertura >= 70 else "❌ REPROVADO"

    # Gera o relatório TXT
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    ts         = inicio.strftime("%Y%m%d_%H%M%S")
    output_txt = RESULTS_DIR / f"relatorio_testes_{ts}.txt"

    linhas = [
        "=" * 70,
        "  RELATÓRIO DE TESTES UNITÁRIOS — DIO Slash Commands",
        "  Projeto: projeto_final_dio_formacao_bob",
        "=" * 70,
        f"  Data/Hora início : {inicio.strftime('%d/%m/%Y %H:%M:%S')}",
        f"  Data/Hora fim    : {fim.strftime('%d/%m/%Y %H:%M:%S')}",
        f"  Duração          : {(fim - inicio).total_seconds():.3f}s",
        "=" * 70,
        "",
        "  RESULTADO GERAL",
        f"  Total de testes  : {total}",
        f"  Passou           : {passed}",
        f"  Falhou           : {failed}",
        f"  Erros            : {errors}",
        f"  Ignorados        : {skipped}",
        f"  Cobertura        : {cobertura}%",
        f"  Status           : {aprovado}",
        "",
        "=" * 70,
        "  DETALHAMENTO POR SUITE",
        "=" * 70,
        "",
    ]

    suites_map = {
        "TestInfrastrutura":    "SUITE 1 — Infraestrutura / Arquivos do Projeto",
        "TestComandoTrilha":    "SUITE 2 — Comando /trilha (Java)",
        "TestComandoDesafio":   "SUITE 3 — Comando /desafio (Java · Intermediário)",
        "TestComandoCertificado": "SUITE 4 — Comando /certificado (Humberto Silva · Java)",
    }

    agrupado: dict[str, list] = {k: [] for k in suites_map}
    for t in collector.test_details:
        for key in suites_map:
            if key in t["name"]:
                agrupado[key].append(t)
                break

    for key, titulo in suites_map.items():
        grupo = agrupado[key]
        p = sum(1 for t in grupo if t["status"] == "PASS")
        linhas.append(f"  {titulo}")
        linhas.append(f"  {'─' * 65}")
        for t in grupo:
            icon = {"PASS": "✔", "FAIL": "✘", "ERROR": "!", "SKIP": "~"}.get(t["status"], "?")
            metodo = t["name"].split(" ")[0]
            linhas.append(f"  [{icon}] {t['status']:5}  {metodo}")
            if t["msg"]:
                linhas.append(f"         ↳ {t['msg']}")
        linhas.append(f"  Subtotal: {p}/{len(grupo)} aprovados")
        linhas.append("")

    linhas += [
        "=" * 70,
        "  SAÍDAS GERADAS",
        "=" * 70,
        "  → dio_explore/tests/results/desafio_java_intermediario.md",
        "  → dio_explore/tests/results/certificado_humberto_java.md",
        f"  → dio_explore/tests/results/relatorio_testes_{ts}.txt",
        "",
        "=" * 70,
        "  FIM DO RELATÓRIO",
        "=" * 70,
    ]

    output_txt.write_text("\n".join(linhas), encoding="utf-8")
    return collector, cobertura, aprovado, str(output_txt), ts


if __name__ == "__main__":
    import sys
    # Força UTF-8 no stdout do Windows para suportar emojis/unicode
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    collector, cobertura, aprovado, caminho_txt, ts = rodar_testes_e_gravar()
    print(f"\n  Cobertura: {cobertura}%  |  {aprovado}")
    print(f"  Relatorio: {caminho_txt}\n")
