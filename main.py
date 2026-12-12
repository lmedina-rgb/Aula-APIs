import logging
import os
from enum import Enum

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel

# Carrega as variáveis do arquivo .env (se existir) para o ambiente
load_dotenv()


logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("fastapi")

app = FastAPI(
    title="API da aula",
    summary="API desenvolvida na disciplina de Construção de APIs para IA",
    version="0.1",
    contact={
        "name": "Liosber Medina Garcia",
        "url": "https://github.com/lmedina-rgb/",
        "email": "lmedina@ufg.br",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
)

# Lido da variável de ambiente API_TOKEN; '123' é só o valor padrão da aula
API_TOKEN = os.getenv("API_TOKEN", "123")


def common_api_token(api_token: str = Header()):
    """Confere o token enviado no header 'api-token'."""
    logger.info("Verificando token de API")
    if api_token != API_TOKEN:
        logger.warning("Token de API inválido recebido")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Token de API inválido")
    return api_token


class Numeros(BaseModel):
    numero1: int
    numero2: int


class TipoOperacao(str, Enum):
    soma = "soma"
    subtracao = "subtracao"
    multiplicacao = "multiplicacao"
    divisao = "divisao"


class Resultado(BaseModel):
    resultado: int | float  # int para soma/subtração/multiplicação, float para divisão


@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}


# Soma - Formato 1: números passados na URL
# http://localhost:8000/soma/v1/5/3
@app.get("/soma/v1/{numero1}/{numero2}",
         response_model=Resultado,
         summary="Soma de dois números",
         description="Essa rota realiza a soma de dois números inteiros passados na URL",
         tags=["Operações Matemáticas"],
         deprecated=True)
def soma_v1(numero1: int, numero2: int):
    logger.info(f"Realizando soma: {numero1} + {numero2}")
    total = numero1 + numero2
    return {"resultado": total}


# Soma - Formato 2: números no corpo da requisição, token no header via dependência
@app.post("/soma/v2",
          response_model=Resultado,
          tags=["Operações Matemáticas"],
          dependencies=[Depends(common_api_token)])
def soma_v2(numeros: Numeros):
    logger.info(f"Realizando soma: {numeros.numero1} + {numeros.numero2}")
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


# Soma - Formato 3: números no corpo da requisição, token recebido como parâmetro
@app.post("/soma/v3",
          response_model=Resultado,
          tags=["Operações Matemáticas"])
def soma_v3(numeros: Numeros, api_token: str = Depends(common_api_token)):
    logger.info(f"Realizando soma: {numeros.numero1} + {numeros.numero2}")
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


@app.post("/divisao",
          response_model=Resultado,
          tags=["Operações Matemáticas"])
def divisao(numeros: Numeros):
    logger.info(f"Realizando divisão: {numeros.numero1} / {numeros.numero2}")
    if numeros.numero2 == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Não é permitido realizar divisão por zero")
    return {"resultado": numeros.numero1 / numeros.numero2}


@app.post("/operacao_matematica/V1",
          response_model=Resultado,
          tags=["Operações Matemáticas"])
def operacao_matematica(numeros: Numeros, operacao: TipoOperacao):
    logger.info(
        f"Realizando operação: {numeros.numero1} {operacao.value} {numeros.numero2}")
    if operacao == TipoOperacao.soma:
        resultado = numeros.numero1 + numeros.numero2
    elif operacao == TipoOperacao.subtracao:
        resultado = numeros.numero1 - numeros.numero2
    elif operacao == TipoOperacao.multiplicacao:
        resultado = numeros.numero1 * numeros.numero2
    else:  # TipoOperacao.divisao
        if numeros.numero2 == 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Não é permitido realizar divisão por zero")
        resultado = numeros.numero1 / numeros.numero2
    return {"resultado": resultado}
