# API de Chamados de Suporte

**Estudante:** Saulo Victo Soares  
**Matrícula N°:** 2025013853

## Objetivo
API REST em Python com Flask para o CRUD completo de chamados de suporte. Os dados ficam salvos em um banco SQLite. O ambiente e as dependências são gerenciados com `uv`, e a documentação interativa (OpenAPI/Swagger 2.0) é gerada com o `Flasgger`.

Cada chamado tem os campos `id`, `titulo`, `descricao`, `solicitante`, `prioridade` e `status`.

## Requisitos
* Python `>=3.14`
* [`uv`](https://docs.astral.sh/uv/) instalado
* Git

## Instalação

```bash
git clone https://github.com/Saulo-victo/chamados-ads.git
cd chamados-ads
uv sync --locked
```

O `uv sync --locked` cria o ambiente virtual `.venv` e instala as versões exatas registradas no `uv.lock` (Flask e Flasgger).

## Inicialização do banco de dados

```bash
uv run flask --app app init-db
```

O comando cria o arquivo `instance/chamados.sqlite` e a tabela `chamados` definida em [`schema.sql`](schema.sql). O schema usa `CREATE TABLE IF NOT EXISTS`, então rodar o comando de novo **não apaga** os registros de um banco já inicializado.

> A pasta `instance/` guarda o banco local e está no `.gitignore`, por isso não vai para o repositório.

## Execução da API

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação (Swagger UI)
Com a API em execução, acesse:

* **Swagger UI:** http://localhost:5000/apidocs/
* **Especificação OpenAPI (JSON):** http://localhost:5000/apispec_1.json

## Endpoints

| Método | Rota | Descrição | Respostas |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está funcionando | `200` |
| `POST` | `/chamados` | Cadastra um chamado (status inicial `aberto`) | `201` com o chamado criado, `400` se os dados forem inválidos |
| `GET` | `/chamados` | Lista todos os chamados | `200` com um array (`[]` se não houver registros) |
| `GET` | `/chamados/{id}` | Consulta um chamado pelo ID | `200`, ou `404` com mensagem JSON |
| `PUT` | `/chamados/{id}` | Atualiza título, descrição, solicitante, prioridade e status, mantendo o ID | `200` com o chamado atualizado, `400` se os dados forem inválidos, `404` se o chamado não existir |
| `DELETE` | `/chamados/{id}` | Exclui o chamado | `204` sem corpo, ou `404` com mensagem JSON |

Mensagem de erro para ID inexistente:

```json
{ "mensagem": "Chamado não encontrado" }
```

## Exemplos de JSON

### Cadastro: `POST /chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta `201 Created` (o `id` é gerado pelo banco):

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

### Atualização: `PUT /chamados/{id}`

Todos os campos são obrigatórios:

```json
{
  "titulo": "Impressora sem conexão - Cabo trocado",
  "descricao": "Cabo de rede substituído e driver reinstalado.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "em_andamento"
}
```

### Exemplos com `curl`

```bash
# Cadastrar
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'

# Listar
curl -i http://localhost:5000/chamados

# Consultar (troque 1 pelo ID retornado no cadastro)
curl -i http://localhost:5000/chamados/1

# Atualizar
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão - Cabo trocado", "descricao": "Cabo de rede substituído e driver reinstalado.", "solicitante": "Ana", "prioridade": "baixa", "status": "em_andamento"}'

# Excluir
curl -i -X DELETE http://localhost:5000/chamados/1
```

## Validações
* O corpo da requisição deve ser um objeto JSON.
* `titulo`, `descricao`, `solicitante` e `prioridade` são obrigatórios no cadastro. No `PUT`, `status` também é obrigatório.
* Campos ausentes, vazios ou que não sejam texto geram `400` com mensagem JSON, por exemplo `{"mensagem": "O campo titulo está vazio. Por favor, preencha"}`.

## Estrutura do projeto

```
app.py          # Rotas da API e documentação Flasgger
db.py           # Conexão com o SQLite e comando init-db
schema.sql      # Criação da tabela chamados
pyproject.toml  # Dependências do projeto
uv.lock         # Versões travadas das dependências
TESTES.md       # Registro dos testes realizados
```

## Testes
Os testes de persistência (incluindo reinícios da API) estão registrados em [`TESTES.md`](TESTES.md).
