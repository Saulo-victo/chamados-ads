from flask import Flask, request
from flasgger import Swagger

chamados = []
proximo_id = 1

app = Flask(__name__)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para gerenciamento de chamados de suporte em memória.",
        "version": "1.0.0",
    },
    "basePath": "/",
    "schemes": ["http", "https"],
}

swagger = Swagger(app, template=swagger_template)


@app.get("/")
def inicio():
    """
    Verifica o status da API
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return {"mensagem": "API de chamados em funcionamento"}


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastra um novo chamado de suporte
    ---
    tags:
      - Chamados
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do chamado a ser cadastrado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    global proximo_id
    data = request.get_json()

    novo_chamado = {
        "id": proximo_id,
        "titulo": data["titulo"],
        "descricao": data["descricao"],
        "solicitante": data["solicitante"],
        "prioridade": data["prioridade"],
        "status": "aberto",
    }

    chamados.append(novo_chamado)
    proximo_id += 1
    return novo_chamado, 201


@app.get("/chamados")
def get_chamados():
    """
    Lista todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados em memória (retorna [] se estiver vazia)
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return chamados


@app.get("/chamados/<int:id_chamado>")
def get_chamados_by_id(id_chamado):
    """
    Consulta um chamado específico pelo identificador
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id_chamado
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Dados do chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id_chamado:
            return chamado

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:id_chamado>")
def update_chamada(id_chamado):
    """
    Atualiza os dados de um chamado existente
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id_chamado
        type: integer
        required: true
        description: Identificador único do chamado a ser atualizado
      - in: body
        name: body
        required: true
        description: Novos dados do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão (atualizado)
            descricao:
              type: string
              example: Cabo de rede substituído, aguardando teste.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão (atualizado)
            descricao:
              type: string
              example: Cabo de rede substituído, aguardando teste.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_andamento
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id_chamado:
            dados = request.get_json()

            chamado_atualizado = {
                "id": id_chamado,
                "titulo": dados["titulo"],
                "descricao": dados["descricao"],
                "solicitante": dados["solicitante"],
                "status": dados["status"],
                "prioridade": dados["prioridade"],
            }

            chamados[indice] = chamado_atualizado
            return chamado_atualizado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:id_chamado>")
def delete_chamado(id_chamado):
    """
    Remove um chamado pelo identificador
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id_chamado
        type: integer
        required: true
        description: Identificador único do chamado a ser removido
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id_chamado:
            chamados.pop(indice)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404