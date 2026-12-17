from pathlib import Path

from flasgger import Swagger
from flask import Flask, request

from db import get_db, init_app


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor, preencha"
    return None


def linha_para_dict(linha):
    return {
        "id": linha["id"],
        "titulo": linha["titulo"],
        "descricao": linha["descricao"],
        "solicitante": linha["solicitante"],
        "prioridade": linha["prioridade"],
        "status": linha["status"],
    }


app = Flask(__name__)

Path(app.instance_path).mkdir(parents=True, exist_ok=True)
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
init_app(app)


swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para gerenciamento de chamados de suporte com persistência em SQLite.",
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
      400:
        description: Dados inválidos ou campos obrigatórios vazios
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: O campo titulo está vazio. Por favor, preencha
    """
    data = request.get_json(silent=True)
    erro = validar_dados(data, ("titulo", "descricao", "solicitante", "prioridade"))
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            data["titulo"].strip(),
            data["descricao"].strip(),
            data["solicitante"].strip(),
            data["prioridade"].strip(),
            "aberto",
        ),
    )
    db.commit()

    chamado = db.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (cursor.lastrowid,),
    ).fetchone()

    return linha_para_dict(chamado), 201


@app.get("/chamados")
def get_chamados():
    """
    Lista todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados no banco de dados (retorna [] se não houver registros)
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
    db = get_db()
    linhas = db.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        ORDER BY id
        """
    ).fetchall()

    return [linha_para_dict(linha) for linha in linhas], 200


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
    db = get_db()
    chamado = db.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (id_chamado,),
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return linha_para_dict(chamado), 200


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
      400:
        description: Dados inválidos ou campos obrigatórios vazios
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: O campo titulo está vazio. Por favor, preencha
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json(silent=True)
    erro = validar_dados(
        dados, ("titulo", "descricao", "solicitante", "prioridade", "status")
    )
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    existente = db.execute(
        "SELECT id FROM chamados WHERE id = ?",
        (id_chamado,),
    ).fetchone()

    if existente is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    db.execute(
        """
        UPDATE chamados
        SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
        WHERE id = ?
        """,
        (
            dados["titulo"].strip(),
            dados["descricao"].strip(),
            dados["solicitante"].strip(),
            dados["prioridade"].strip(),
            dados["status"].strip(),
            id_chamado,
        ),
    )
    db.commit()

    chamado_atualizado = db.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (id_chamado,),
    ).fetchone()

    return linha_para_dict(chamado_atualizado), 200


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
    db = get_db()
    cursor = db.execute(
        "DELETE FROM chamados WHERE id = ?",
        (id_chamado,),
    )
    db.commit()

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204
