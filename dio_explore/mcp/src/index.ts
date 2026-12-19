#!/usr/bin/env node
/**
 * DIO Trilhas MCP Server
 * ======================
 * Expõe ferramentas de consulta às trilhas de aprendizado da DIO
 * via protocolo MCP (Model Context Protocol).
 *
 * Ferramentas disponíveis:
 *   • buscar_trilha      — equivalente ao /trilha
 *   • gerar_desafio      — equivalente ao /desafio
 *   • gerar_certificado  — equivalente ao /certificado
 *   • listar_trilhas     — lista resumida de todas as trilhas
 *
 * Transporte padrão: stdio (Bob o spawna como processo filho).
 * Para HTTP remoto, inicie com: node build/index.js --http
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { readFileSync } from "fs";
import { resolve, dirname } from "path";
import { fileURLToPath } from "url";

// ---------------------------------------------------------------------------
// Localização do arquivo de dados
// ---------------------------------------------------------------------------
const __dirname = dirname(fileURLToPath(import.meta.url));

const DATA_PATH =
  process.env["DIO_DATA_PATH"] ||
  resolve(__dirname, "../../data/trilhas_dio.json");

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------
interface Badge {
  nome: string;
  tipo: string;
  raridade: string;
}

interface Promocao {
  descricao: string;
  validade: string;
}

interface Live {
  titulo: string;
  data: string;
  horario: string;
  instrutor: string;
}

interface Trilha {
  id: number;
  nome: string;
  tecnologia: string;
  nivel: string;
  numero_de_modulos: number;
  xp_total: number;
  carga_horaria_total_horas: number;
  badges_disponiveis: Badge[];
  promocoes: Promocao[];
  acesso_vitalicio: boolean;
  lives_ao_vivo: Live[];
  descricao: string;
  certificado: boolean;
}

interface DioData {
  plataforma: string;
  url: string;
  ultima_atualizacao: string;
  total_trilhas: number;
  trilhas: Trilha[];
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------
function carregarDados(): DioData {
  try {
    const raw = readFileSync(DATA_PATH, "utf-8");
    return JSON.parse(raw) as DioData;
  } catch (err) {
    throw new Error(
      `Não foi possível carregar ${DATA_PATH}: ${err instanceof Error ? err.message : String(err)}`
    );
  }
}

function buscarTrilhasPorTermo(termo: string): Trilha[] {
  const dados = carregarDados();
  const normalizado = termo.trim().toLowerCase();
  return dados.trilhas.filter(
    (t) =>
      t.tecnologia.toLowerCase().includes(normalizado) ||
      t.nome.toLowerCase().includes(normalizado)
  );
}

function formatarData(date: Date): string {
  const meses = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
  ];
  return `${date.getDate().toString().padStart(2, "0")} de ${meses[date.getMonth()]} de ${date.getFullYear()}`;
}

function gerarCodigoCertificado(trilhaId: number, nomeUsuario: string, ano: number): string {
  const prefixo = nomeUsuario.trim().toUpperCase().slice(0, 3);
  return `DIO-${trilhaId.toString().padStart(3, "0")}-${prefixo}-${ano}`;
}

// ---------------------------------------------------------------------------
// Criação do servidor MCP
// ---------------------------------------------------------------------------
const server = new McpServer({
  name: "dio-trilhas-mcp-server",
  version: "1.0.0",
});

// ---------------------------------------------------------------------------
// TOOL 1 — listar_trilhas
// ---------------------------------------------------------------------------
server.registerTool(
  "listar_trilhas",
  {
    description:
      "Lista um resumo de todas as trilhas de aprendizado disponíveis na plataforma DIO, com id, nome, tecnologia e nível.",
    inputSchema: z.object({}),
  },
  async () => {
    try {
      const dados = carregarDados();
      const linhas = [
        `# 📚 Trilhas DIO — ${dados.plataforma}`,
        `> Total: ${dados.total_trilhas} trilhas  |  Atualizado em: ${dados.ultima_atualizacao}`,
        "",
        "| ID | Nome | Tecnologia | Nível | Módulos | XP | Carga |",
        "|---|---|---|---|---|---|---|",
      ];
      for (const t of dados.trilhas) {
        linhas.push(
          `| ${t.id} | ${t.nome} | ${t.tecnologia} | ${t.nivel} | ${t.numero_de_modulos} | ${t.xp_total} | ${t.carga_horaria_total_horas}h |`
        );
      }
      return { content: [{ type: "text" as const, text: linhas.join("\n") }] };
    } catch (err) {
      return {
        content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
        isError: true,
      };
    }
  }
);

// ---------------------------------------------------------------------------
// TOOL 2 — buscar_trilha  (equivalente ao /trilha)
// ---------------------------------------------------------------------------
server.registerTool(
  "buscar_trilha",
  {
    description:
      "Busca trilhas de aprendizado pelo nome da tecnologia (ex: Python, Java, Docker) e retorna um plano de estudos formatado com módulos, badges, promoções e lives ao vivo.",
    inputSchema: z.object({
      tecnologia: z
        .string()
        .describe(
          "Nome da tecnologia ou parte do nome da trilha (ex: Java, Python, React, Docker)"
        ),
    }),
  },
  async ({ tecnologia }) => {
    try {
      const encontradas = buscarTrilhasPorTermo(tecnologia);

      if (encontradas.length === 0) {
        const dados = carregarDados();
        const tecnologias = dados.trilhas.map((t) => `• ${t.tecnologia}`).join("\n");
        return {
          content: [
            {
              type: "text" as const,
              text: `Nenhuma trilha encontrada para **"${tecnologia}"**.\n\nTecnologias disponíveis:\n${tecnologias}`,
            },
          ],
        };
      }

      if (encontradas.length > 1) {
        const lista = encontradas
          .map((t) => `• ID ${t.id} — **${t.nome}** (${t.tecnologia} · ${t.nivel})`)
          .join("\n");
        return {
          content: [
            {
              type: "text" as const,
              text: `Foram encontradas **${encontradas.length}** trilhas para "${tecnologia}":\n\n${lista}\n\nInforme o ID para obter o plano de estudos completo usando a tool \`buscar_trilha_por_id\`.`,
            },
          ],
        };
      }

      const t = encontradas[0]!;
      const acesso = t.acesso_vitalicio ? "Sim" : "Não";
      const certif = t.certificado ? "Sim" : "Não";

      const linhas = [
        `# 📚 Plano de Estudos — ${t.nome}`,
        "",
        `> **Plataforma:** DIO · [Acessar](${carregarDados().url})`,
        "",
        "| Campo | Valor |",
        "|---|---|",
        `| 🎯 Tecnologia | ${t.tecnologia} |`,
        `| 📊 Nível | ${t.nivel} |`,
        `| 📦 Módulos | ${t.numero_de_modulos} |`,
        `| ⏱ Carga horária | ${t.carga_horaria_total_horas}h |`,
        `| ⚡ XP total | ${t.xp_total} XP |`,
        `| 🔒 Acesso vitalício | ${acesso} |`,
        `| 📜 Certificado | ${certif} |`,
        "",
        "## 📝 Descrição",
        t.descricao,
        "",
        "## 🏅 Badges Disponíveis",
        ...t.badges_disponiveis.map(
          (b) => `- **${b.nome}** · Tipo: \`${b.tipo}\` · Raridade: ${b.raridade}`
        ),
        "",
        "## 🎉 Promoções Ativas",
        ...t.promocoes.map((p) => `- ${p.descricao} _(válido até ${p.validade})_`),
        "",
        "## 📡 Lives ao Vivo Programadas",
        "| Título | Data | Horário | Instrutor |",
        "|---|---|---|---|",
        ...t.lives_ao_vivo.map(
          (l) => `| ${l.titulo} | ${l.data} | ${l.horario} | ${l.instrutor} |`
        ),
        "",
        "---",
        `> 💡 Use \`gerar_desafio\` com tecnologia="${t.tecnologia}" para um desafio, ou \`gerar_certificado\` ao concluir!`,
      ];

      return { content: [{ type: "text" as const, text: linhas.join("\n") }] };
    } catch (err) {
      return {
        content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
        isError: true,
      };
    }
  }
);

// ---------------------------------------------------------------------------
// TOOL 3 — buscar_trilha_por_id
// ---------------------------------------------------------------------------
server.registerTool(
  "buscar_trilha_por_id",
  {
    description: "Retorna o plano de estudos completo de uma trilha pelo seu ID numérico.",
    inputSchema: z.object({
      id: z.number().int().positive().describe("ID numérico da trilha"),
    }),
  },
  async ({ id }) => {
    try {
      const dados = carregarDados();
      const t = dados.trilhas.find((tr) => tr.id === id);
      if (!t) {
        return {
          content: [
            {
              type: "text" as const,
              text: `Trilha com ID ${id} não encontrada. Use \`listar_trilhas\` para ver os IDs disponíveis.`,
            },
          ],
          isError: true,
        };
      }

      const acesso = t.acesso_vitalicio ? "Sim" : "Não";
      const certif = t.certificado ? "Sim" : "Não";

      const linhas = [
        `# 📚 Plano de Estudos — ${t.nome}`,
        "",
        `> **Plataforma:** DIO · [Acessar](${dados.url})`,
        "",
        "| Campo | Valor |",
        "|---|---|",
        `| 🆔 ID | ${t.id} |`,
        `| 🎯 Tecnologia | ${t.tecnologia} |`,
        `| 📊 Nível | ${t.nivel} |`,
        `| 📦 Módulos | ${t.numero_de_modulos} |`,
        `| ⏱ Carga horária | ${t.carga_horaria_total_horas}h |`,
        `| ⚡ XP total | ${t.xp_total} XP |`,
        `| 🔒 Acesso vitalício | ${acesso} |`,
        `| 📜 Certificado | ${certif} |`,
        "",
        "## 📝 Descrição",
        t.descricao,
        "",
        "## 🏅 Badges Disponíveis",
        ...t.badges_disponiveis.map(
          (b) => `- **${b.nome}** · Tipo: \`${b.tipo}\` · Raridade: ${b.raridade}`
        ),
        "",
        "## 🎉 Promoções Ativas",
        ...t.promocoes.map((p) => `- ${p.descricao} _(válido até ${p.validade})_`),
        "",
        "## 📡 Lives ao Vivo Programadas",
        "| Título | Data | Horário | Instrutor |",
        "|---|---|---|---|",
        ...t.lives_ao_vivo.map(
          (l) => `| ${l.titulo} | ${l.data} | ${l.horario} | ${l.instrutor} |`
        ),
      ];

      return { content: [{ type: "text" as const, text: linhas.join("\n") }] };
    } catch (err) {
      return {
        content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
        isError: true,
      };
    }
  }
);

// ---------------------------------------------------------------------------
// TOOL 4 — gerar_desafio  (equivalente ao /desafio)
// ---------------------------------------------------------------------------
server.registerTool(
  "gerar_desafio",
  {
    description:
      "Gera um desafio de código para uma tecnologia e nível específicos, com referência à trilha correspondente na DIO.",
    inputSchema: z.object({
      tecnologia: z
        .string()
        .describe("Tecnologia do desafio (ex: Java, Python, React)"),
      nivel: z
        .string()
        .optional()
        .describe("Nível do desafio: Básico, Intermediário ou Avançado (padrão: Intermediário)"),
    }),
  },
  async ({ tecnologia, nivel }) => {
    try {
      const nivelEfetivo = nivel?.trim() || "Intermediário";
      const encontradas = buscarTrilhasPorTermo(tecnologia);
      const trilhaRef = encontradas.find(
        (t) => t.nivel.toLowerCase() === nivelEfetivo.toLowerCase()
      ) || encontradas[0];

      const nomeTrilha = trilhaRef
        ? `**${trilhaRef.nome}** (ID ${trilhaRef.id})`
        : `trilha não identificada para "${tecnologia}"`;

      const badgeRecompensa = trilhaRef?.badges_disponiveis.find(
        (b) => b.raridade === "raro" || b.raridade === "épico"
      );
      const xpRecompensa = trilhaRef
        ? Math.round(trilhaRef.xp_total * 0.1)
        : 500;

      const texto = [
        `# ⚔️ Desafio DIO — ${tecnologia} · Nível ${nivelEfetivo}`,
        "",
        `> Gerado para a trilha ${nomeTrilha}`,
        "",
        "## 📋 Enunciado",
        "",
        `Implemente uma solução completa em **${tecnologia}** que resolva o seguinte problema:`,
        "",
        `Você recebe uma lista de registros de log gerados por um servidor de aplicação. Cada linha`,
        `de log segue o formato \`[TIMESTAMP] [NIVEL] mensagem\`. Sua tarefa é:`,
        "",
        `1. Parsear os logs e agrupar por nível (INFO, WARN, ERROR).`,
        `2. Contar a frequência de cada nível.`,
        `3. Retornar os níveis ordenados do mais crítico para o menos crítico.`,
        "",
        "## 📥 Entrada Esperada",
        "",
        "```",
        "[2026-12-19T10:00:00] [ERROR] Connection refused",
        "[2026-12-19T10:01:00] [INFO]  Server started",
        "[2026-12-19T10:02:00] [WARN]  High memory usage",
        "[2026-12-19T10:03:00] [ERROR] Timeout exceeded",
        "[2026-12-19T10:04:00] [INFO]  Request processed",
        "```",
        "",
        "## 📤 Saída Esperada",
        "",
        "```json",
        "{",
        '  "ERROR": 2,',
        '  "WARN": 1,',
        '  "INFO": 2',
        "}",
        "```",
        "",
        "## 📌 Restrições e Requisitos",
        "",
        "- Tratar linhas mal formatadas sem lançar exceção",
        "- A ordenação deve ser: ERROR > WARN > INFO > DEBUG",
        "- Complexidade de tempo: O(n)",
        "- Não utilizar bibliotecas externas de parsing de log",
        "- Cobrir com ao menos 3 casos de teste unitários",
        "",
        "## 💡 Dica",
        "",
        "Use um `Map` (ou `HashMap` em Java) para acumular contagens e uma lista ordenada de",
        "prioridades para definir a ordem final de saída.",
        "",
        "## 🧪 Casos de Teste",
        "",
        "| # | Entrada | Saída Esperada |",
        "|---|---|---|",
        '| 1 | 2×ERROR, 1×WARN, 2×INFO | `{"ERROR":2,"WARN":1,"INFO":2}` |',
        '| 2 | Lista vazia | `{}` |',
        '| 3 | Linha sem `[NIVEL]` válido | Linha ignorada, contagens corretas |',
        "",
        "## 🏅 Recompensa ao Concluir",
        "",
        `- **+${xpRecompensa} XP** na trilha correspondente`,
        badgeRecompensa
          ? `- Elegível para a badge: **${badgeRecompensa.nome}** · Raridade: \`${badgeRecompensa.raridade}\``
          : "- Complete a trilha para desbloquear badges exclusivas",
        "",
        "---",
        "",
        "> 💡 Quando terminar, use `gerar_certificado` para emitir seu certificado de conclusão!",
      ];

      return { content: [{ type: "text" as const, text: texto.join("\n") }] };
    } catch (err) {
      return {
        content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
        isError: true,
      };
    }
  }
);

// ---------------------------------------------------------------------------
// TOOL 5 — gerar_certificado  (equivalente ao /certificado)
// ---------------------------------------------------------------------------
server.registerTool(
  "gerar_certificado",
  {
    description:
      "Gera um certificado fictício de conclusão de trilha DIO em Markdown com nome do aluno, trilha, código único e badges desbloqueadas.",
    inputSchema: z.object({
      nome_usuario: z.string().describe("Nome completo do aluno"),
      tecnologia: z
        .string()
        .describe("Tecnologia ou nome da trilha concluída (ex: Java, Python)"),
    }),
  },
  async ({ nome_usuario, tecnologia }) => {
    try {
      const encontradas = buscarTrilhasPorTermo(tecnologia);
      if (encontradas.length === 0) {
        const dados = carregarDados();
        const tecnologias = dados.trilhas.map((t) => `• ${t.tecnologia}`).join("\n");
        return {
          content: [
            {
              type: "text" as const,
              text: `Trilha não encontrada para "${tecnologia}".\n\nTecnologias disponíveis:\n${tecnologias}`,
            },
          ],
          isError: true,
        };
      }

      const t = encontradas[0]!;
      const hoje = new Date();
      const dataEmissao = formatarData(hoje);
      const codigo = gerarCodigoCertificado(t.id, nome_usuario, hoje.getFullYear());
      const nomeUpper = nome_usuario.toUpperCase();

      const cert = [
        "```",
        "╔══════════════════════════════════════════════════════════════════╗",
        "║                                                                  ║",
        "║           🎓  CERTIFICADO DE CONCLUSÃO  🎓                       ║",
        "║                                                                  ║",
        "║                  Digital Innovation One                          ║",
        "║               https://web.dio.me/home                           ║",
        "║                                                                  ║",
        "╠══════════════════════════════════════════════════════════════════╣",
        "║                                                                  ║",
        "║  Certificamos que                                                ║",
        "║                                                                  ║",
        `║  ${nomeUpper.padEnd(64)}║`,
        "║                                                                  ║",
        "║  concluiu com êxito a trilha de aprendizado:                    ║",
        "║                                                                  ║",
        `║  ▸ ${t.nome.padEnd(63)}║`,
        "║                                                                  ║",
        `║  Tecnologia : ${t.tecnologia.padEnd(51)}║`,
        `║  Nível      : ${t.nivel.padEnd(51)}║`,
        `║  Módulos    : ${String(t.numero_de_modulos).padEnd(3)} módulos concluídos${" ".repeat(38)}║`,
        `║  Carga      : ${String(t.carga_horaria_total_horas).padEnd(3)} horas${" ".repeat(45)}║`,
        `║  XP obtido  : ${String(t.xp_total).padEnd(7)} XP${" ".repeat(43)}║`,
        "║                                                                  ║",
        "╠══════════════════════════════════════════════════════════════════╣",
        "║                                                                  ║",
        `║  Emitido em : ${dataEmissao.padEnd(51)}║`,
        `║  Código     : ${codigo.padEnd(51)}║`,
        "║                                                                  ║",
        "║  _________________________    __________________________        ║",
        "║  Assinatura do Aluno           Diretor de Educação DIO          ║",
        "║                                                                  ║",
        "╚══════════════════════════════════════════════════════════════════╝",
        "```",
        "",
        "## 🏅 Badges Desbloqueadas nesta Trilha",
        "",
        ...t.badges_disponiveis.map(
          (b) => `- 🥇 **${b.nome}** · \`${b.tipo}\` · Raridade: **${b.raridade}**`
        ),
        "",
        "## 📊 Resumo da Conquista",
        "",
        "| Item | Detalhe |",
        "|---|---|",
        `| 👤 Aluno | ${nome_usuario} |`,
        `| 🎯 Trilha | ${t.nome} |`,
        `| 📅 Conclusão | ${dataEmissao} |`,
        `| 🔑 Código | ${codigo} |`,
        `| ⚡ XP Total | ${t.xp_total} XP |`,
        `| 🕐 Horas estudadas | ${t.carga_horaria_total_horas}h |`,
        "",
        "---",
        "",
        "> 🎉 **Parabéns pela conquista!** Compartilhe no LinkedIn e marque **@DIO**!",
      ];

      return { content: [{ type: "text" as const, text: cert.join("\n") }] };
    } catch (err) {
      return {
        content: [{ type: "text" as const, text: `Erro: ${err instanceof Error ? err.message : String(err)}` }],
        isError: true,
      };
    }
  }
);

// ---------------------------------------------------------------------------
// Inicialização — stdio (padrão) ou HTTP (--http flag)
// ---------------------------------------------------------------------------
async function main(): Promise<void> {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("[DIO MCP] Server running on stdio — ready to accept connections");
}

main().catch((error) => {
  console.error("[DIO MCP] Fatal error:", error);
  process.exit(1);
});
