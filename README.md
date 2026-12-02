# Dev_Api — API REST com Python e Flask

Projeto de estudo de Python backend. A API permite cadastrar, consultar, atualizar e excluir desenvolvedores e suas habilidades. O repositório reúne duas implementações do mesmo exercício.

| Arquivo | Implementação |
| --- | --- |
| `app.py` | Flask com funções e decoradores `@app.route`. |
| `app_restful.py` | Flask-RESTful com classes `Resource` e rotas registradas em `api.add_resource()`. |

## Como executar

No Windows, pelo Git Bash, clone o projeto e instale as dependências em um ambiente virtual.

```bash
git clone https://github.com/hendersonmauriciobatista-png/Dev_Api.git
cd Dev_Api
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

Execute uma das versões por vez, pois ambas usam a porta 5000 por padrão.

```bash
python app_restful.py
```

Para rodar a versão Flask tradicional, use `python app.py`. Use o Postman para enviar requisições para `http://127.0.0.1:5000`.

## Rotas

| Método | Rota | Flask tradicional | Flask-RESTful |
| --- | --- | --- | --- |
| GET | `/dev/` | Lista todos | — |
| POST | `/dev/` | Cadastra e gera o campo `id` com base no tamanho da lista | Cadastra o JSON recebido e retorna **201 Created** |
| GET | `/dev/<int:id>/` | Consulta pela posição | Consulta pela posição |
| PUT | `/dev/<int:id>/` | Substitui o registro na posição | Substitui o registro na posição |
| DELETE | `/dev/<int:id>/` | Exclui o registro na posição | Exclui o registro na posição |

## Exemplo no Postman

Com o Flask-RESTful rodando, envie um **POST** para `http://127.0.0.1:5000/dev/`. Em **Body → raw → JSON**, use este exemplo.

```json
{
  "id": "3",
  "nome": "Alfred",
  "habilidades": ["Python", "Flask", "Flask-RESTful"]
}
```

Com os dois registros iniciais na lista, um **GET** em `/dev/2/` retorna o Alfred. Para atualizar o registro inteiro com **PUT**, envie um JSON no mesmo formato para `/dev/2/`. O **GET** e o **DELETE** usam a posição na URL e podem ser enviados com o Body vazio. Na versão Flask-RESTful, as operações individuais retornam **404 Not Found** quando a posição solicitada não existe. No PUT, envie um JSON válido para verificar esse cenário.

## Conceitos aplicados

- Métodos HTTP e operações CRUD.
- Listas, dicionários e classes em Python.
- Serialização e desserialização JSON.
- Tratamento de exceções com `try` e `except`.

## Limitações do exercício

- Os dados ficam em memória e voltam ao estado inicial quando o servidor reinicia.
- O número da URL é a posição na lista e começa em zero. Uma exclusão desloca as posições seguintes. O campo `id` do JSON é um dado do registro.
- O exemplo deixa a validação dos campos do JSON para uma etapa futura.

## Melhorias futuras

- [ ] Listagem geral na versão Flask-RESTful.
- [ ] Identificadores independentes da posição na lista.
- [ ] Integração com banco de dados.
- [ ] Validação do JSON e padronização dos códigos HTTP nas duas versões.
- [ ] Testes automatizados e documentação OpenAPI.

## Autor

Henderson Batista · [GitHub](https://github.com/hendersonmauriciobatista-png)
