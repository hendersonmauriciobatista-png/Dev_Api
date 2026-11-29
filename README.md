\# Dev\_Api — API REST com Python e Flask



\## Sobre o projeto



API REST desenvolvida durante os estudos de Python Backend

e Flask, com o objetivo de aplicar conceitos de comunicação

HTTP, operações CRUD e manipulação de dados.



O projeto permite gerenciar desenvolvedores e suas

habilidades técnicas.



\## Tecnologias utilizadas



\- Python

\- Flask

\- JSON

\- Postman

\- PyCharm

\- Git

\- GitHub



\## Funcionalidades



\- Listar todos os desenvolvedores.

\- Consultar um desenvolvedor.

\- Cadastrar novos desenvolvedores.

\- Atualizar registros.

\- Excluir registros.

\- Tratar exceções na consulta individual.



\## Endpoints da API



| Método | Endpoint | Descrição |

|--------|----------|-----------|

| GET | /dev/ | Listar desenvolvedores |

| GET | /dev/0/ | Consultar desenvolvedor |

| POST | /dev/ | Cadastrar desenvolvedor |

| PUT | /dev/0/ | Atualizar desenvolvedor |

| DELETE | /dev/0/ | Excluir desenvolvedor |



\## Exemplo de requisição POST



```json

{

&#x20;   "nome": "Henderson",

&#x20;   "habilidades": \["Python", "Flask"]

}

```



\## Como executar o projeto



\### 1. Clonar o repositório



```bash

git clone https://github.com/hendersonmauriciobatista-png/Dev\_Api.git

```



\### 2. Acessar o diretório



```bash

cd Dev\_Api

```



\### 3. Instalar o Flask



```bash

pip install flask

```



\### 4. Executar a aplicação



```bash

python app.py

```



\### 5. Acessar a API



http://127.0.0.1:5000/dev/



As requisições podem ser realizadas utilizando o Postman.



\## Conceitos aplicados



\- Desenvolvimento Backend.

\- APIs REST.

\- Métodos HTTP.

\- Operações CRUD.

\- Listas e dicionários em Python.

\- Serialização e desserialização JSON.

\- Tratamento de exceções.

\- Controle de versões com Git.



\## Limitações atuais



\- Armazenamento de dados em memória.

\- Consultas individuais baseadas na posição da lista.

\- Ausência de banco de dados.

\- Tratamento de exceções parcial.

\- Códigos HTTP ainda não padronizados.



\## Melhorias futuras



\- \[ ] Integração com banco de dados.

\- \[ ] Implementação de identificadores únicos.

\- \[ ] Validação dos dados recebidos.

\- \[ ] Padronização das respostas HTTP.

\- \[ ] Testes automatizados com Pytest.

\- \[ ] Documentação com Swagger/OpenAPI.



\## Status do projeto



Em desenvolvimento — projeto educacional e de portfólio.



\## Autor



Henderson Batista



Python Backend | APIs REST | Automação de Processos



\[GitHub](https://github.com/hendersonmauriciobatista-png)

