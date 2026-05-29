from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulando um banco de dados
usuarios = [
    {"id": 1, "nome": "Tomaello", "idade": 15},
    {"id": 2, "nome": "Gomes", "idade": 16}
]

#Rota principal (GET)
@app.route('/')
def home():
    return "Bem vindo á minha primeira API!"

#Rota para listar todos os usuários
@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return jsonify(usuarios)

#Rota para buscar um usuário por ID
@app.route('/usuarios/<int:id>', methods=['GET'])
def buscar_usuarios(id):
    usuario = next((u for u in usuarios if u["id"] == id), None)
    if usuario:
        return jsonify(usuario)
    else:
        return jsonify({"erro": "Usuário não encontrado"}), 484
    
#Rota para adicionar um novo usuário (POST)
@app.route('/usuarios', methods=['POST'])
def adicionar_usuario():
    novo = request.get_json()
    novo["id"] = len(usuarios) + 1
    usuarios.apprend(novo)
    return jsonify(novo), 201

if __name__ == '__main__':
    app.run(debug=True)