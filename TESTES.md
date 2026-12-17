# Registro de Testes — Persistência com SQLite

**Estudante:** Saulo Victo Soares  
**Matrícula N°:** 2025013853  

## Ambiente
* Banco inicializado com `uv run flask --app app init-db`.
* API iniciada com `uv run flask --app app run`.
* Requisições feitas por um cliente HTTP. As mesmas operações podem ser reproduzidas na Swagger UI (`/apidocs/`).
* Os IDs usados nos testes são os **retornados pela API** no cadastro. Abaixo eles aparecem como **ID_A** (primeiro chamado) e **ID_B** (segundo chamado). Nesta execução, a API retornou **ID_A = 1** e **ID_B = 2**. Para o ID inexistente foi usado **1002** (ID_B + 1000), que nunca foi cadastrado.
* Nos passos marcados com 🔄, a API foi **encerrada e iniciada de novo** antes da requisição.

---

## Parte 1 — Cadastro e listagem

### Passo 1: listar com o banco vazio
* **Requisição:** `GET /chamados`
* **Esperado:** `200` e `[]`.
* **Obtido:** `200`, corpo `[]`.
* **Resultado:** ✅ Sucesso.

### Passo 2: cadastrar dois chamados
* **Requisição:** `POST /chamados`
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **Esperado:** `201`, ID gerado pelo banco e `status` `"aberto"`.
* **Obtido:** `201`, corpo:
```json
{"id": 1, "titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media", "status": "aberto"}
```
  → **ID_A = 1**
* **Resultado:** ✅ Sucesso.

* **Requisição:** `POST /chamados`
```json
{
  "titulo": "Projetor sem imagem",
  "descricao": "O projetor da sala 03 liga, mas não exibe sinal HDMI.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
* **Esperado:** `201`, ID diferente do primeiro e `status` `"aberto"`.
* **Obtido:** `201`, corpo com `"id": 2` e `"status": "aberto"` → **ID_B = 2**
* **Resultado:** ✅ Sucesso.

### Passo 3: validação no cadastro
* **Requisição:** `POST /chamados` com `"titulo": ""`
* **Esperado:** `400` com mensagem JSON, sem gravar nada no banco.
* **Obtido:** `400`, `{"mensagem": "O campo titulo está vazio. Por favor, preencha"}`.
* **Resultado:** ✅ Sucesso.

---

## Parte 2 — Persistência do cadastro

### Passo 4 🔄: consultar o chamado após reiniciar a API
* **Requisição:** `GET /chamados/1` (ID_A)
* **Esperado:** `200` com os dados cadastrados no Passo 2.
* **Obtido:** `200`, mesmos dados do cadastro (`"titulo": "Impressora sem conexão"`, `"status": "aberto"`).
* **Resultado:** ✅ Sucesso. O registro continuou no banco depois do reinício.

### Passo 5: listar após o reinício
* **Requisição:** `GET /chamados`
* **Esperado:** `200` com os dois chamados.
* **Obtido:** `200`, array com os chamados de `id` 1 e 2.
* **Resultado:** ✅ Sucesso.

---

## Parte 3 — Atualização persistida

### Passo 6: atualizar o primeiro chamado
* **Requisição:** `PUT /chamados/1` (ID_A)
```json
{
  "titulo": "Impressora sem conexão - Cabo trocado",
  "descricao": "Cabo de rede substituído e driver reinstalado.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "em_andamento"
}
```
* **Esperado:** `200`, mesmo ID e campos atualizados.
* **Obtido:** `200`, corpo:
```json
{"id": 1, "titulo": "Impressora sem conexão - Cabo trocado", "descricao": "Cabo de rede substituído e driver reinstalado.", "solicitante": "Ana", "prioridade": "baixa", "status": "em_andamento"}
```
* **Resultado:** ✅ Sucesso. O ID foi mantido.

### Passo 7: validação na atualização
* **Requisição:** `PUT /chamados/1` sem o campo `status`
* **Esperado:** `400` com mensagem JSON, sem alterar o registro.
* **Obtido:** `400`, `{"mensagem": "O campo status está vazio. Por favor, preencha"}`.
* **Resultado:** ✅ Sucesso.

### Passo 8 🔄: conferir a atualização após reiniciar a API
* **Requisição:** `GET /chamados/1` (ID_A)
* **Esperado:** `200` com os dados do Passo 6 (o envio inválido do Passo 7 não pode ter mudado nada).
* **Obtido:** `200`, `"titulo": "Impressora sem conexão - Cabo trocado"`, `"prioridade": "baixa"`, `"status": "em_andamento"`.
* **Resultado:** ✅ Sucesso.

### Passo 9: conferir que o outro chamado não mudou
* **Requisição:** `GET /chamados/2` (ID_B)
* **Esperado:** `200` com os dados originais do Carlos.
* **Obtido:** `200`, `"titulo": "Projetor sem imagem"`, `"prioridade": "alta"`, `"status": "aberto"`.
* **Resultado:** ✅ Sucesso. A atualização mudou só o chamado ID_A.

---

## Parte 4 — Exclusão persistida

### Passo 10: excluir o primeiro chamado
* **Requisição:** `DELETE /chamados/1` (ID_A)
* **Esperado:** `204`, sem corpo.
* **Obtido:** `204`, corpo vazio.
* **Resultado:** ✅ Sucesso.

### Passo 11 🔄: consultar o chamado excluído após reiniciar a API
* **Requisição:** `GET /chamados/1` (ID_A)
* **Esperado:** `404` com mensagem JSON.
* **Obtido:** `404`, `{"mensagem": "Chamado não encontrado"}`.
* **Resultado:** ✅ Sucesso. A exclusão continuou valendo depois do reinício.

### Passo 12: conferir que o outro chamado não foi excluído
* **Requisição:** `GET /chamados/2` (ID_B) e `GET /chamados`
* **Esperado:** `200` com o chamado ID_B, e a listagem contendo apenas ele.
* **Obtido:** `GET /chamados/2` → `200` com os dados originais. `GET /chamados` → `200`, array só com o chamado de `id` 2.
* **Resultado:** ✅ Sucesso.

---

## Parte 5 — IDs inexistentes

### Passo 13: consultar ID inexistente
* **Requisição:** `GET /chamados/1002`
* **Esperado:** `404` com mensagem JSON.
* **Obtido:** `404`, `{"mensagem": "Chamado não encontrado"}`.
* **Resultado:** ✅ Sucesso.

### Passo 14: atualizar ID inexistente
* **Requisição:** `PUT /chamados/1002`
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de edição em ID inválido.",
  "solicitante": "Teste",
  "prioridade": "media",
  "status": "aberto"
}
```
* **Esperado:** `404`, sem criar nem alterar registros.
* **Obtido:** `404`, `{"mensagem": "Chamado não encontrado"}`.
* **Resultado:** ✅ Sucesso.

### Passo 15: excluir ID inexistente
* **Requisição:** `DELETE /chamados/1002`
* **Esperado:** `404` com mensagem JSON.
* **Obtido:** `404`, `{"mensagem": "Chamado não encontrado"}`.
* **Resultado:** ✅ Sucesso.

### Passo 16: conferir que nada mudou
* **Requisição:** `GET /chamados`
* **Esperado:** `200` com apenas o chamado ID_B, sem alterações.
* **Obtido:** `200`, array só com o chamado de `id` 2 e os dados originais.
* **Resultado:** ✅ Sucesso.

---

## Parte 6 — Reinicializar o banco não apaga registros

### Passo 17: rodar `init-db` com o banco já criado
* **Comando:** `uv run flask --app app init-db` e depois `GET /chamados/2`
* **Esperado:** o comando roda sem erro e o chamado ID_B continua no banco.
* **Obtido:** saída `Banco de dados inicializado.`; `GET /chamados/2` → `200` com os dados do chamado.
* **Resultado:** ✅ Sucesso. O `CREATE TABLE IF NOT EXISTS` mantém os dados.

---

## Resumo

| Verificação | Resultado |
| :--- | :--- |
| Cadastro, reinício e consulta | ✅ |
| Atualização, reinício e conferência dos novos dados | ✅ |
| Exclusão, reinício e consulta retornando 404 | ✅ |
| Atualizar ou excluir um chamado não muda os demais | ✅ |
| Consulta, atualização e exclusão de ID inexistente retornam 404 | ✅ |
| Validações retornam 400 sem alterar o banco | ✅ |
| `init-db` não apaga registros existentes | ✅ |
