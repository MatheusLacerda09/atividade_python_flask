from flask import Flask, jsonify, request
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello():
    return "Hello World!"

@app.route('/biblioteca', methods=['GET'])
def lista_biblioteca():
    return biblioteca

@app.route("/biblioteca/<isbn>", methods=['GET'])
def listar_jogo(isbn):
    for l in biblioteca:
        if l['isbn'] == isbn:
            return l
    return jsonify(f"mensagem: {isbn} não encontrado"), 404

@app.route("/biblioteca/insert", methods=['POST'])
def criar_jogo():
    novo_jogo = request.get_json()
    biblioteca.append(novo_jogo)
    dados.salvar_no_arquivo(biblioteca)
    return "Jogo inserido com sucesso", 201

@app.route("/biblioteca/delete/<isnb>", methods=['DELETE'])
def delete_jogo(isbn):
    for l in biblioteca:
        if l['isbn'] == isbn:
            biblioteca.remove(l)
            dados.salvar_no_arquivo(biblioteca)
            return "", 204
    return jsonify(f"mensagem: {isbn} não encontrado"), 404

@app.route("/biblioteca/update/<isnb>", methods=['PUT'])
def update_jogo(isbn):
    dados = request..get_json()
    for l in biblioteca:
        if l['isbn'] == isbn:
            l.update(dados)
            dados.salvar_no_arquivo(biblioteca)
            return jsonify(l), 200
return jsonify(f"mensagem: {isbn} não encontrado"), 404

if __name__ == '__main__':
    app.run(debug=True)