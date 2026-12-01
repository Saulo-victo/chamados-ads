# API de Chamados de Suporte

**Estudante:** Saulo Victo Soares  
**Matrícula N°:** 2025013853

## Objetivo
API desenvolvida em Python com Flask e gerenciamento de ambiente e dependências com `uv` para cadastro, listagem e consulta por identificador de chamados de suporte armazenados em memória.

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

## Endpoints Disponíveis

| Método | Rota | Descrição | Status de Sucesso |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica o funcionamento da API | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo ID | `200 OK` (ou `404 Not Found`) |

---

## Exemplos de Uso

### 1. Verificar status da API (`GET /`)
```bash
curl -i http://localhost:5000/
```

**Resposta esperada (`200 OK`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### 2. Cadastrar um chamado (`POST /chamados`)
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

### 3. Listar todos os chamados (`GET /chamados`)
```bash
curl -i http://localhost:5000/chamados
```

**Resposta esperada (`200 OK`):**
```json
[
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
]
```
*(Caso não haja chamados cadastrados, retorna `[]`.)*

### 4. Consultar chamado por ID (`GET /chamados/{id}`)
```bash
curl -i http://localhost:5000/chamados/1
```

* **Quando existir (`200 OK`):** retorna o objeto JSON do chamado correspondente.
* **Quando não existir (`404 Not Found`):**
```json
{
  "mensagem": "Chamado não encontrado"
}
```
