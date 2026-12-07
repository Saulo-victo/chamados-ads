# Registro de Testes Manuais — Swagger UI

**Estudante:** Saulo Victo Soares  
**Matrícula N°:** 2025013853  

Testes executados sequencialmente a partir do servidor recém-iniciado (`http://localhost:5000/apidocs/`), utilizando a interface interativa do Flasgger (Swagger UI).

---

### Passo 1 — Listar sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` e array vazio `[]`.
* **Status e resultado observados:** HTTP `200 OK`, corpo `[]`.
* **Indicação:** Sucesso.

---

### Passo 2 — Cadastrar dois chamados diferentes
* **Operação executada (Chamado 1):** `POST /chamados`
* **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **Resultado esperado:** HTTP `201`, ID único gerado e `status` inicial `"aberto"`.
* **Status e resultado observados:** HTTP `201 Created`, retornado o objeto com `"id": 1` e `"status": "aberto"`.
* **Indicação:** Sucesso.

* **Operação executada (Chamado 2):** `POST /chamados`
* **JSON enviado:**
```json
{
  "titulo": "Projetor sem imagem",
  "descricao": "O projetor da sala 03 liga, mas não exibe sinal HDMI.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
* **Resultado esperado:** HTTP `201`, ID distinto do primeiro e `status` inicial `"aberto"`.
* **Status e resultado observados:** HTTP `201 Created`, retornado o objeto com `"id": 2` e `"status": "aberto"`.
* **Indicação:** Sucesso.

---

### Passo 3 — Listar os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` com array contendo os dois registros cadastrados.
* **Status e resultado observados:** HTTP `200 OK`, retornados os 2 registros cadastrados (`id: 1` e `id: 2`).
* **Indicação:** Sucesso.

---

### Passo 4 — Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** HTTP `200` e os dados correspondentes a cada identificador.
* **Status e resultado observados:**
  * `GET /chamados/1`: HTTP `200 OK`, retornados os dados do chamado da Ana (`id: 1`).
  * `GET /chamados/2`: HTTP `200 OK`, retornados os dados do chamado do Carlos (`id: 2`).
* **Indicação:** Sucesso.

---

### Passo 5 — Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão - Cabo trocado",
  "descricao": "Cabo de rede substituído e driver reinstalado.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "baixa"
}
```
* **Resultado esperado:** HTTP `200`, mesmo `id` (`1`) e campos atualizados.
* **Status e resultado observados:** HTTP `200 OK`, retornado o chamado com `"id": 1` e os novos valores nos campos editados.
* **Indicação:** Sucesso.

---

### Passo 6 — Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Primeiro chamado atualizado e segundo chamado preservado.
* **Status e resultado observados:**
  * `GET /chamados/1`: HTTP `200 OK`, exibindo `status: "em_andamento"` e demais alterações do Passo 5.
  * `GET /chamados/2`: HTTP `200 OK`, exibindo os dados originais do chamado do Carlos sem alterações.
* **Indicação:** Sucesso.

---

### Passo 7 — Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** HTTP `204`, sem corpo na resposta.
* **Status e resultado observados:** HTTP `204 No Content`, corpo vazio.
* **Indicação:** Sucesso.

---

### Passo 8 — Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** HTTP `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
* **Indicação:** Sucesso.

---

### Passo 9 — Listar novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado.
* **Status e resultado observados:** HTTP `200 OK`, array contendo apenas o registro de `"id": 2`.
* **Indicação:** Sucesso.

---

### Passo 10 — Atualizar e excluir um ID inexistente
* **Operação executada (Atualização):** `PUT /chamados/999`
* **JSON enviado:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de edição em ID inválido.",
  "solicitante": "Teste",
  "status": "aberto",
  "prioridade": "media"
}
```
* **Resultado esperado:** HTTP `404`, sem alterar os registros existentes.
* **Status e resultado observados:** HTTP `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.

* **Operação executada (Exclusão):** `DELETE /chamados/999`
* **Resultado esperado:** HTTP `404`, sem alterar os registros existentes.
* **Status e resultado observados:** HTTP `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`. Conferido via `GET /chamados` que o registro `id: 2` permaneceu intacto.
* **Indicação:** Sucesso.