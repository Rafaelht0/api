# API Calculadora (FastAPI)

API simples de calculadora usando FastAPI, com operações básicas via endpoint HTTP.

## Requisitos

- Python 3.10+
- `fastapi`
- `uvicorn`

Instalação:

```bash
pip install fastapi uvicorn
```

## Como executar

```bash
uvicorn api:app --reload
```

O servidor inicia por padrão em `http://127.0.0.1:8000`.

## Endpoint

### `GET /calculadora`

Parâmetros de query:

- `a` (int): primeiro número
- `b` (int): segundo número
- `operacao` (string): `soma`, `subtracao`, `multiplicacao`, `divisao`

Exemplo:

```bash
curl "http://127.0.0.1:8000/calculadora?a=10&b=2&operacao=divisao"
```

Resposta de sucesso:

```json
{
  "numero1": 10,
  "numero2": 2,
  "operacao": "divisao",
  "resultado": 5
}
```

Erros possíveis:

- Divisão por zero:

```json
{
  "erro": "divisao por 0 não esta disponivel"
}
```

- Operação inválida:

```json
{
  "erro": "escreva uma operação valida"
}
```

## Observações

- A documentação interativa padrão do FastAPI fica em `http://127.0.0.1:8000/docs`.
