from flask import Flask, request

chamados = []
proximo_id = 1

app = Flask(__name__)

@app.get("/")
def inicio():
    return {
  "mensagem": "API de chamados em funcionamento"
}

@app.post("/chamados")
def cadastrar_chamado():
    global proximo_id
    global chamados
    data = request.get_json()

    data["id"] = proximo_id
    data["status"] = "aberto"

    chamados.append(data)
    proximo_id = proximo_id + 1
    return data, 201

@app.get("/chamados")
def get_chamados():
    return chamados

@app.get("/chamados/<int:id_chamado>")
def get_chamados_by_id(id_chamado): 
    for chamado in chamados:
        if chamado["id"] == id_chamado:
            return chamado
        
    return {"mensagem": "Chamado não encontrado"}, 404