from flask import Flask, request
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

desenvolvedores = [
    {"id": "1", "nome": "Mauricio", "habilidades": ["Python", "Flask"]},
    {"id": "2", "nome": "Guiuliano", "habilidades": ["Python", "Django"]},
]


class Desenvolvedor(Resource):
    def get(self, id):
        try:
            return desenvolvedores[id]
        except IndexError:
            return {"erro": "Desenvolvedor não encontrado"}, 404

    def put(self, id):
        dados = request.get_json()
        try:
            desenvolvedores[id] = dados
            return desenvolvedores[id]
        except IndexError:
            return {"erro": "Desenvolvedor não encontrado"}, 404

    def delete(self, id):
        try:
            del desenvolvedores[id]
        except IndexError:
            return {"erro": "Desenvolvedor não encontrado"}, 404
        return {"mensagem": "Desenvolvedor excluído"}, 200


class ListaDesenvolvedores(Resource):
    def post(self):
        dados = request.get_json()
        desenvolvedores.append(dados)
        return dados, 201


api.add_resource(Desenvolvedor, "/dev/<int:id>/")
api.add_resource(ListaDesenvolvedores, "/dev/")


if __name__ == "__main__":
    app.run()
