---
description: Gera um desafio de código aleatório baseado na tecnologia e nível informados pelo usuário.
---

O usuário quer um desafio de código. Os argumentos fornecidos são: **$ARGUMENTS**

Interprete `$ARGUMENTS` como: `{tecnologia} {nivel}` (ex: `Python Básico`, `JavaScript Avançado`, `Java Intermediário`). Se apenas a tecnologia for fornecida, assuma nível **Intermediário**. Se nenhum argumento for fornecido, peça ao usuário que informe a tecnologia e o nível desejado.

Siga estes passos:

1. Leia o arquivo `dio_explore/data/trilhas_dio.json` e verifique se existe uma trilha correspondente à tecnologia e nível informados, para manter coerência com o currículo da plataforma.
2. Gere **um único desafio de código** original, prático e realista para a tecnologia e nível escolhidos. Varie o tipo de desafio a cada chamada (algoritmo, manipulação de dados, API, estrutura de dados, refatoração, etc.).
3. Apresente o desafio no seguinte formato Markdown:

---

# ⚔️ Desafio DIO — {tecnologia} · Nível {nivel}

> Gerado aleatoriamente para a trilha **{nome da trilha correspondente, se houver}**

## 📋 Enunciado

{Descrição clara e detalhada do desafio. Mínimo de 3 parágrafos explicando o contexto, o problema a ser resolvido e os requisitos funcionais.}

## 📥 Entrada Esperada

{Descreva o formato da entrada, com exemplo concreto.}

## 📤 Saída Esperada

{Descreva o formato da saída, com exemplo concreto.}

## 📌 Restrições e Requisitos

Liste de 3 a 6 restrições técnicas ou boas práticas que devem ser seguidas. Exemplos:
- A solução deve ter complexidade O(n) ou melhor
- Não utilizar bibliotecas externas
- Tratar casos de borda (lista vazia, valores negativos, etc.)

## 💡 Dica

{Uma dica sutil que orienta o raciocínio sem entregar a solução.}

## 🧪 Casos de Teste

| # | Entrada | Saída Esperada |
|---|---|---|
| 1 | {exemplo 1} | {resultado 1} |
| 2 | {exemplo 2} | {resultado 2} |
| 3 | {exemplo borda} | {resultado borda} |

## 🏅 Recompensa ao Concluir

- **+{xp coerente com o nível} XP** na trilha correspondente
- Elegível para a badge: **{nome de uma badge da trilha, se existir}**

---

> 💡 Quando terminar, compartilhe sua solução no Discord da comunidade DIO!  
> Use `/certificado {seu nome} {nome da trilha}` para gerar seu certificado ao concluir a trilha completa.
