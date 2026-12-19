---
description: Busca uma trilha no arquivo trilhas_dio.json pela tecnologia e exibe um plano de estudos formatado com todos os módulos.
---

O usuário quer consultar uma trilha de estudos da DIO. A tecnologia desejada é: **$ARGUMENTS**

Siga estes passos:

1. Leia o arquivo `dio_explore/data/trilhas_dio.json`.
2. Localize a trilha cujo campo `tecnologia` ou `nome` contenha (case-insensitive) o termo informado em `$ARGUMENTS`. Se encontrar mais de uma, liste todas as correspondências e peça ao usuário para escolher uma pelo `id`.
3. Se nenhuma trilha for encontrada, informe educadamente e liste todas as tecnologias disponíveis no arquivo.
4. Quando uma trilha for identificada, apresente o plano de estudos no seguinte formato Markdown:

---

# 📚 Plano de Estudos — {nome}

> **Plataforma:** DIO · [Acessar](https://web.dio.me/home)

| Campo | Valor |
|---|---|
| 🎯 Tecnologia | {tecnologia} |
| 📊 Nível | {nivel} |
| 📦 Módulos | {numero_de_modulos} |
| ⏱ Carga horária | {carga_horaria_total_horas}h |
| ⚡ XP total | {xp_total} XP |
| 🔒 Acesso vitalício | Sim / Não |
| 📜 Certificado | Sim / Não |

## 📝 Descrição
{descricao}

## 🗂 Módulos do Curso
Liste os módulos de forma numerada e detalhada. Como o JSON não contém a lista individual de módulos, **infira e crie módulos coerentes** com a tecnologia, nível e carga horária da trilha, distribuindo o conteúdo de forma lógica e progressiva. Cada módulo deve ter: número, título descritivo e carga horária estimada.

Exemplo de formatação:
| # | Módulo | Carga Horária |
|---|---|---|
| 1 | Introdução e ambiente de desenvolvimento | Xh |
| ... | ... | ... |

## 🏅 Badges Disponíveis
Para cada badge em `badges_disponiveis`, exiba:
- **{nome}** · Tipo: `{tipo}` · Raridade: `{raridade}`

## 🎉 Promoções Ativas
Para cada item em `promocoes`, exiba:
- {descricao} _(válido até {validade})_

## 📡 Lives ao Vivo Programadas
Para cada live em `lives_ao_vivo`, exiba:
| Título | Data | Horário | Instrutor |
|---|---|---|---|
| {titulo} | {data} | {horario} | {instrutor} |

---

> 💡 **Dica:** Use `/desafio {tecnologia} {nivel}` para gerar um desafio de código desta trilha, ou `/certificado {seu nome} {nome da trilha}` ao concluí-la!
