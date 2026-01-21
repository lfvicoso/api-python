# Controle de Clientes e Placas

API REST para cadastro e consulta de clientes e suas placas de carro.

## Requisitos
- Docker
- Docker Compose

## Como rodar
```bash
docker compose up --build
```

A API ficará disponível em `http://localhost:8000`.

## Documentacao

A documentacao OpenAPI fica disponivel em:
- `http://localhost:8000/docs`
- `http://localhost:8000/redoc`

## Endpoints

- `POST /cliente`  
  Cria um novo cliente.

- `PUT /cliente/{id}`  
  Atualiza um cliente existente.

- `DELETE /cliente/{id}`  
  Remove um cliente existente.

- `GET /cliente/{id}`  
  Consulta dados de um cliente.

- `GET /consulta/final-placa/{numero}`  
  Lista clientes cuja placa termina com o número informado.

## Exemplos

Criar cliente:
```bash
curl -X POST http://localhost:8000/cliente \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Maria Silva",
    "telefone": "11999990000",
    "cpf": "12345678900",
    "placa_carro": "ABC1D23"
  }'
```

Consultar cliente:
```bash
curl http://localhost:8000/cliente/1
```

Buscar por final da placa:
```bash
curl http://localhost:8000/consulta/final-placa/3
```

## Testes

```bash
docker compose run --rm --build api pytest
```

Ou localmente:
```bash
pytest
```
