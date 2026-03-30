from flask import Flask, request, jsonify
import json
import os 

app = Flask(__name__) 
ARQUIVO_JSON = 'produtos.json'

def ler_dados():
    if not os.path.exists(ARQUIVO_JSON):
        return []
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def salvar_dados(dados):

    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascil=False)

@app.route('/produtos', methods=['POST'])
def criar_produto():
    dados_novo_produtos = request.get_json()
    produtos = ler_dados()

    novo_id = 1 if len(produtos) == 0 else produtos[-1]['id'] + 1
    dados_novo_produtos['id'] = novo_id

    produtos.append(dados_novo_produtos)
    salvar_dados(produtos)

    return jsonify({"mensagem": "Produto cadastrado com sucesso!", "produto": dados_novo_produtos}), 201

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    produtos = ler_dados()
    return jsonify(produtos), 200

@app.route('/produtos/<int:id>', methods=['GET'])
def buscar_produto(id):
    produtos = ler_dados()
    for produto in produtos:
        if produto['id'] == id:
            return jsonify(produto), 200
    return jsonify({"erro": "Produto não encontrado"}), 404

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar_produto(id):
    dados_atualizados = request.get_json()
    produtos = ler_dados()
    
    for produto in produtos:
        if produto['id'] == id:
            
            produto.update(dados_atualizados)
            produto['id'] = id 
            salvar_dados(produtos)
            return jsonify({"mensagem": "Produto atualizado com sucesso!", "produto": produto}), 200
            
    return jsonify({"erro": "Produto não encontrado"}), 404


@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    produtos = ler_dados()
    
    for i, produto in enumerate(produtos):
        if produto['id'] == id:
            produto_removido = produtos.pop(i)
            salvar_dados(produtos)
            return jsonify({"mensagem": "Produto removido com sucesso!", "produto": produto_removido}), 200
            
    return jsonify({"erro": "Produto não encontrado"}), 404



if __name__ == '__main__':
    
    app.run(debug=True)
