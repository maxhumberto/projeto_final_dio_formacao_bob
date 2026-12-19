# ⚔️ Desafio DIO — Java / Spring Boot / Maven · Nível Intermediário

> Gerado para a trilha **Desenvolvimento de APIs com Spring Boot** (ID 12)

---

## 📋 Enunciado

Você foi contratado como desenvolvedor back-end em uma startup de logística. A equipe precisa de um endpoint REST que gerencie o rastreamento de encomendas. Sua tarefa é implementar, usando **Spring Boot + Spring Data JPA**, um serviço de rastreamento de pacotes que persista eventos de localização no banco de dados.

O sistema deve permitir que um cliente cadastre uma nova encomenda (POST), adicione eventos de rastreamento a ela (POST em sub-recurso) e consulte o histórico completo de movimentações de um pacote pelo seu código de rastreio (GET). Cada evento deve registrar: localização, status (EM_TRANSITO, SAIU_PARA_ENTREGA, ENTREGUE, DEVOLVIDO) e timestamp automático.

A aplicação deve ser stateless, respeitando os princípios REST (verbos HTTP corretos, códigos de resposta adequados, URIs semânticas) e deve retornar respostas no formato JSON com tratamento de erros via `@ControllerAdvice`.

---

## 📥 Entrada Esperada

**POST** `/api/encomendas`
```json
{
  "codigoRastreio": "BR123456789BR",
  "remetente": "João Silva",
  "destinatario": "Maria Costa",
  "pesoKg": 2.5
}
```

**POST** `/api/encomendas/{codigoRastreio}/eventos`
```json
{
  "localizacao": "Centro de Distribuição SP - Guarulhos",
  "status": "EM_TRANSITO"
}
```

**GET** `/api/encomendas/{codigoRastreio}`

---

## 📤 Saída Esperada

**GET** `/api/encomendas/BR123456789BR`
```json
{
  "codigoRastreio": "BR123456789BR",
  "remetente": "João Silva",
  "destinatario": "Maria Costa",
  "pesoKg": 2.5,
  "status": "EM_TRANSITO",
  "eventos": [
    {
      "localizacao": "Centro de Distribuição SP - Guarulhos",
      "status": "EM_TRANSITO",
      "timestamp": "2026-12-19T14:30:00"
    }
  ]
}
```

---

## 📌 Restrições e Requisitos

- Usar `@RestController`, `@Service` e `@Repository` seguindo a arquitetura em camadas
- O `codigoRastreio` deve ser único — retornar `409 Conflict` em duplicatas
- Encomenda não encontrada deve retornar `404 Not Found` com mensagem descritiva
- O `timestamp` do evento deve ser gerado automaticamente no servidor (`LocalDateTime.now()`)
- Tratar `status` inválido com `400 Bad Request` e mensagem clara
- Usar `@Valid` + `@NotBlank` / `@NotNull` nas entidades de entrada

---

## 💡 Dica

Pense na relação entre `Encomenda` e `EventoRastreamento` como `@OneToMany(cascade = CascadeType.ALL, fetch = FetchType.LAZY)`. O status atual da encomenda pode ser derivado do último evento inserido.

---

## 🧪 Casos de Teste

| # | Entrada | Saída Esperada |
|---|---|---|
| 1 | POST `/api/encomendas` com payload válido | `201 Created` + objeto criado |
| 2 | POST `/api/encomendas` com mesmo `codigoRastreio` | `409 Conflict` |
| 3 | GET `/api/encomendas/INVALIDO999` | `404 Not Found` + mensagem |

---

## 🏅 Recompensa ao Concluir

- **+650 XP** na trilha Desenvolvimento de APIs com Spring Boot
- Elegível para a badge: **RESTful Architect** · Raridade: `raro`

---

> 💡 Quando terminar, compartilhe sua solução no Discord da comunidade DIO!
> Use `/certificado Humberto Silva | Java` para gerar seu certificado ao concluir a trilha completa.
