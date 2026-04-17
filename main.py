from flask import Flask,  jsonify,  request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Criando uma database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///usuario.db"

db = SQLAlchemy(app)

# Definido a tabela no banco de dados -> linhas, colunas
class Info(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False) 
    idade = db.Column(db.Integer, nullable=False)
    email = db.Column(db.String(100), nullable=False)

    # Criar dicionário para passar informações do banco de dados para JSON
    def dicionario(self):
        return{
            "id" : self.id,
            "nome" : self.nome,
            "idade" : self.idade,
            "email" : self.email
        }

with app.app_context():
    db.create_all()


# Criando Rotas -> https por exemplo
# Página Inicial
@app.route("/")
def home():
    return jsonify({"mensagem": "Bem-vindo a API de Usuario"})

# Página de Informações
@app.route("/informacoes", methods=["GET"])
def get_informacoes():
    informacoes = Info.query.all()

    return jsonify([{
            "nome": i.nome,
            "idade" : i.idade,
            "email" : i.email
    } for i in informacoes] )   

@app.route("/informacoes/<int:informacao_id>", methods=["GET"])
def get_informacao_id(informacao_id):
    informacao = Info.query.get(informacao_id)
    if informacao:
        return jsonify(informacao.dicionario())
    else:
        return jsonify({"erro":"Usuario nao encontrado!"}), 404

# POST request
@app.route("/informacoes", methods=["POST"])
def add_informacao():
    dados = request.get_json()

    novo_usuario = Info(nome=dados["nome"],
                        idade=dados['idade'],
                        email=dados["email"])

    db.session.add(novo_usuario)
    db.session.commit()

    return jsonify(novo_usuario.dicionario()), 201

# PUT -> atualizar
@app.route("/informacoes/<int:informacao_id>", methods=["PUT"])
def atualizar_informacao(informacao_id):
    dados = request.get_json()

    usuario = Info.query.get(informacao_id)
    if usuario:
        usuario.nome = dados.get("nome", usuario.nome)
        usuario.idade = dados.get('idade', usuario.idade)
        usuario.email = dados.get("email", usuario.email)

        db.session.commit()

        return jsonify(usuario.dicionario())
    else:
        return jsonify({"erro":"Usuario nao encontrado!"}), 404

# DELETE
@app.route("/informacoes/<int:informacao_id>", methods=["DELETE"])
def delete_informacao(informacao_id):
    usuario =  Info.query.get(informacao_id)

    if usuario:
        db.session.delete(usuario)
        db.session.commit()

        return jsonify({"mensagem":"Usuario foi deletado!"})
    else:
        return jsonify({"erro":"Usuario nao encontrado!"}), 404

if __name__ == "__main__":
    app.run(debug=True) # Manter a API sempre rodando
