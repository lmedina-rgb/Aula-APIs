# Aula-APIs

API de exemplo da disciplina **Construção de APIs para IA**, feita com [FastAPI](https://fastapi.tiangolo.com/). Ela expõe rotas de operações matemáticas (soma, divisão e operação genérica). Algumas rotas exigem um token de API enviado no header.

## Pré-requisitos

- **Python 3.13** ou mais recente
- **[uv](https://docs.astral.sh/uv/)**: gerenciador de ambiente e dependências que o projeto usa (arquivos `pyproject.toml` e `uv.lock`)

Para instalar o uv:

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Confira se a instalação funcionou com `uv --version`.

## 1. Baixar o projeto

```bash
git clone <url-do-repositorio>
cd Aula-APIs
```

## 2. Instalar as bibliotecas

```bash
uv sync
```

Esse comando cria o ambiente virtual `.venv` e instala as versões exatas registradas no `uv.lock`:

- `fastapi[standard]`: o framework, junto com o servidor (Uvicorn) e o comando `fastapi`
- `python-dotenv`: lê as configurações do arquivo `.env`

Se o Python 3.13 não estiver instalado, o uv baixa essa versão sozinho.

<details>
<summary>Alternativa sem uv (pip)</summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # Windows (PowerShell)
# source .venv/bin/activate         # Linux / macOS
pip install "fastapi[standard]" python-dotenv
```

No Windows, se o `Activate.ps1` for bloqueado, rode antes `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

Nesse caso, as versões instaladas são as mais recentes, não as do `uv.lock`.
</details>

## 3. Criar o arquivo `.env`

A aplicação lê o token de API da variável de ambiente `API_TOKEN`. O `.env` é **opcional**: se ele não existir, o token padrão é `123`.

Para usar outro token, copie o modelo e edite o valor:

```powershell
Copy-Item .env.example .env         # Windows (PowerShell)
# cp .env.example .env              # Linux / macOS
```

O `.env` resultante:

```env
API_TOKEN=123
```

| Variável    | Obrigatória | Padrão | Para que serve                                         |
|-------------|-------------|--------|--------------------------------------------------------|
| `API_TOKEN` | Não         | `123`  | Token exigido no header `api-token` de `/soma/v2` e `/soma/v3` |

> O `.env` está no `.gitignore` e **não deve ser commitado**. Ao criar uma nova variável, acrescente-a também ao `.env.example`.

## 4. Executar a aplicação

```bash
uv run fastapi dev main.py
```

O servidor sobe em **http://127.0.0.1:8000**. No modo `dev`, ele reinicia sozinho a cada vez que um arquivo é salvo.

| Endereço                         | O que tem                                   |
|----------------------------------|---------------------------------------------|
| http://127.0.0.1:8000/docs       | Documentação interativa (Swagger) para testar as rotas |
| http://127.0.0.1:8000/redoc      | Documentação em formato de leitura           |
| http://127.0.0.1:8000/teste      | Rota simples para conferir se a API está no ar |

Para parar o servidor, use `Ctrl+C`.

Outras formas de executar:

```bash
uv run fastapi dev main.py --port 8001   # usa outra porta, se a 8000 estiver ocupada
uv run fastapi run main.py               # modo produção: sem recarregar automático, aceita conexões externas
```

Com o ambiente `.venv` ativado, dá para omitir o `uv run`: `fastapi dev main.py`.

## 5. Testar as rotas

| Método | Rota                                   | Token? | Entrada                                              |
|--------|----------------------------------------|--------|------------------------------------------------------|
| GET    | `/teste`                               | Não    | —                                                    |
| GET    | `/soma/v1/{numero1}/{numero2}`         | Não    | Números na URL (rota marcada como *deprecated*)      |
| POST   | `/soma/v2`                             | Sim    | JSON `{"numero1": 7, "numero2": 2}`                  |
| POST   | `/soma/v3`                             | Sim    | JSON `{"numero1": 7, "numero2": 2}`                  |
| POST   | `/divisao`                             | Não    | JSON `{"numero1": 7, "numero2": 2}`                  |
| POST   | `/operacao_matematica/V1?operacao=...` | Não    | JSON no corpo; `operacao` = `soma`, `subtracao`, `multiplicacao` ou `divisao` |

O jeito mais fácil de testar é pelo `/docs`. Nas rotas com token, preencha o campo `api-token` com o valor do `API_TOKEN`.

Pelo terminal:

```powershell
# Windows (PowerShell)
Invoke-RestMethod http://127.0.0.1:8000/soma/v1/5/3

Invoke-RestMethod -Method Post http://127.0.0.1:8000/soma/v2 `
  -Headers @{ "api-token" = "123" } `
  -ContentType "application/json" `
  -Body '{"numero1": 7, "numero2": 2}'
```

```bash
# Linux / macOS
curl http://127.0.0.1:8000/soma/v1/5/3

curl -X POST http://127.0.0.1:8000/soma/v2 \
  -H "api-token: 123" \
  -H "Content-Type: application/json" \
  -d '{"numero1": 7, "numero2": 2}'
```

Respostas esperadas:

| Situação                         | Código | Resposta                                                   |
|----------------------------------|--------|------------------------------------------------------------|
| Tudo certo                       | 200    | `{"resultado": 9}`                                         |
| Token errado                     | 401    | `{"detail": "Token de API inválido"}`                      |
| Header `api-token` ausente       | 422    | Erro de validação apontando `api-token`                    |
| Divisão por zero                 | 400    | `{"detail": "Não é permitido realizar divisão por zero"}`  |

## Problemas comuns

| Erro                                                   | Causa e solução |
|--------------------------------------------------------|-----------------|
| `fastapi : O termo 'fastapi' não é reconhecido`        | O ambiente `.venv` não está ativado. Use `uv run fastapi dev main.py` ou ative o `.venv`. |
| `ModuleNotFoundError: No module named 'dotenv'`        | Faltou instalar as bibliotecas. Rode `uv sync`. |
| `[Errno 10048]` / `address already in use`             | A porta 8000 está ocupada. Use `--port 8001`. |
| `IndentationError: expected an indented block`         | Tem uma linha sem o recuo de 4 espaços dentro de uma função. Confira e salve o arquivo antes de rodar. |
| O token do `.env` não é aceito                         | O arquivo precisa se chamar exatamente `.env` e ficar na raiz do projeto. Depois de alterá-lo, reinicie o servidor. |

## Estrutura do projeto

```
Aula-APIs/
├── main.py           # aplicação FastAPI (rotas, modelos e verificação do token)
├── pyproject.toml    # dependências do projeto
├── uv.lock           # versões exatas das dependências (gerado pelo uv)
├── .python-version   # versão do Python usada pelo uv
├── .env.example      # modelo do arquivo .env
└── .gitignore
```

Para adicionar uma biblioteca nova, use `uv add <nome>`. O comando atualiza o `pyproject.toml` e o `uv.lock` de uma vez.
