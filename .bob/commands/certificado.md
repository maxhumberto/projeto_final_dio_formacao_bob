---
description: Gera um certificado de conclusão em Markdown com o nome do usuário e a trilha concluída, baseado nos dados do arquivo trilhas_dio.json.
---

O usuário deseja gerar um certificado de conclusão. Os argumentos fornecidos são: **$ARGUMENTS**

Interprete `$ARGUMENTS` como: `{nome do usuário} | {nome ou tecnologia da trilha}` (ex: `João Silva | Python`, `Maria Costa | Desenvolvimento Web Full Stack com JavaScript`). O separador pode ser `|`, `,` ou espaço após o nome. Se não for possível identificar os dois campos, peça-os separadamente.

Siga estes passos:

1. Leia o arquivo `dio_explore/data/trilhas_dio.json`.
2. Localize a trilha pelo `nome` ou `tecnologia` (case-insensitive). Se não encontrar, liste as trilhas disponíveis.
3. Gere a data de emissão como a data atual no formato `DD de {mês por extenso} de YYYY`.
4. Calcule um código de certificado único no formato `DIO-{id da trilha com 3 dígitos}-{primeiras 3 letras do nome em maiúsculo}-{ano}` (ex: `DIO-001-JOA-2026`).
5. Apresente o certificado **exatamente** no formato abaixo, sem alterar a estrutura:

---

```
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
║                  {NOME DO USUÁRIO EM MAIÚSCULO}                 ║
║                                                                  ║
║  concluiu com êxito a trilha de aprendizado:                    ║
║                                                                  ║
║  ▸ {nome da trilha}                                             ║
║                                                                  ║
║  Tecnologia : {tecnologia}                                      ║
║  Nível      : {nivel}                                           ║
║  Módulos    : {numero_de_modulos} módulos concluídos            ║
║  Carga      : {carga_horaria_total_horas} horas                 ║
║  XP obtido  : {xp_total} XP                                     ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  Emitido em : {data de emissão}                                 ║
║  Código     : {codigo do certificado}                           ║
║                                                                  ║
║  _________________________    __________________________        ║
║  Assinatura do Aluno           Diretor de Educação DIO          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## 🏅 Badges Desbloqueadas nesta Trilha

Para cada badge em `badges_disponiveis` da trilha, exiba:

- 🥇 **{nome}** · `{tipo}` · Raridade: **{raridade}**

## 📊 Resumo da Conquista

| Item | Detalhe |
|---|---|
| 👤 Aluno | {nome do usuário} |
| 🎯 Trilha | {nome da trilha} |
| 📅 Conclusão | {data de emissão} |
| 🔑 Código | {codigo do certificado} |
| ⚡ XP Total | {xp_total} XP |
| 🕐 Horas estudadas | {carga_horaria_total_horas}h |

---

> 🎉 **Parabéns pela conquista!** Compartilhe seu certificado no LinkedIn e marque **@DIO** para ser destacado pela comunidade!  
> Para salvar, copie o bloco acima e cole em qualquer editor Markdown.
