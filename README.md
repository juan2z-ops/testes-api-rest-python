# Automação de Testes de API REST em Python

Script em **Python** voltado para **Qualidade de Software (QA)** e validação automatizada de endpoints REST, utilizando a biblioteca `requests` contra a API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com).

## Cenários validados

1. **Teste de conectividade (`GET /posts`)** — verifica status HTTP `200 OK`.
2. **Listagem de recursos (`GET /posts`)** — valida retorno JSON e contagem de registros.
3. **Consulta por ID (`GET /posts/1`)** — valida campos específicos do recurso retornado.
4. **Criação de recurso (`POST /posts`)** — envia payload JSON e valida status HTTP `201 Created`.
5. **Atualização de recurso (`PUT /posts/1`)** — valida alteração completa de dados.
6. **Exclusão de recurso (`DELETE /posts/1`)** — verifica resposta de remoção.
7. **Medição de performance** — calcula o tempo de resposta da requisição (latência < 1s).
8. **Teste negativo** — valida o comportamento da API ao receber payload incompleto.

## Tecnologias utilizadas

- **Python 3**
- **Requests** (requisições HTTP/REST)

## Como executar

```bash
git clone https://github.com/juan2z-ops/testes-api-rest-python.git
cd testes-api-rest-python
pip install -r requirements.txt
python test_api.py
```
