# API de Chamados de Suporte

**Estudante:** Saulo Victo Soares  
**Matrícula N°:** 2025013853

## Objetivo
API REST desenvolvida em Python com Flask, gerenciamento de ambiente e dependências com `uv` e documentação interativa OpenAPI/Swagger 2.0 com `Flasgger` para CRUD completo de chamados de suporte em memória.

## Instalação das Dependências
Para instalar as dependências exatas do projeto a partir do `uv.lock`, execute:

```bash
uv sync --locked
```

## Execução da Aplicação
Para iniciar o servidor localmente ou no GitHub Codespaces, execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação Interativa (Swagger UI)
Com a aplicação em execução, acesse os endereços abaixo:

* **Interface Swagger UI:** `http://localhost:5000/apidocs/`
* **Especificação OpenAPI (JSON):** `http://localhost:5000/apispec_1.json`

Os testes manuais realizados pela Swagger UI estão registrados no arquivo [`TESTES.md`](TESTES.md).

## Endpoints Disponíveis

| Método | Rota | Descrição | Status de Sucesso |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica o funcionamento da API | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{id_chamado}` | Consulta um chamado específico pelo ID | `200 OK` (ou `404 Not Found`) |
| `PUT` | `/chamados/{id_chamado}` | Atualiza os dados de um chamado existente | `200 OK` (ou `404 Not Found`) |
| `DELETE` | `/chamados/{id_chamado}` | Remove um chamado pelo ID | `204 No Content` (ou `404 Not Found`) |

---

## Exemplos de Uso

### Cadastrar um chamado (`POST /chamados`)
```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

**Resposta esperada (`201 Created`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

### Atualizar um chamado (`PUT /chamados/{id_chamado}`)
```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão - Cabo trocado",
    "descricao": "Cabo de rede substituído.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "baixa"
  }'
```

### Excluir um chamado (`DELETE /chamados/{id_chamado}`)
```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```
*(Retorna HTTP `204 No Content` sem corpo).*