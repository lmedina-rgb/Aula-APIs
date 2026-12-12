from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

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


class Numeros(BaseModel):
    numero1: int
    numero2: int


class Resultado(BaseModel):
    resultado: int


@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}


# Soma-Foramto 1
# http://localhost:8000/soma/5/3
@app.get("soma/v1/{numero1}/{numero2}",
         response_model=Resultado,
         summary="Soma de dois números",
         description="Essa rota realiza a soma de dois números inteiros passados na URL",
         tags=["Operações Matemáticas"],
         status_code=status.HTTP_200_OK,
         deprecated=True)
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Passando o número 1 e 2 no corpo da requisição

@app.post("soma/V2/soma Formato2",
          response_model=Resultado,
          tags=["Operações Matemáticas"],
          status_code=status.HTTP_200_OK)
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Passando o número 1 e 2 no corpo da requisição


class Numeros(BaseModel):
    numero1: int
    numero2: int


@app.post("soma/V3/",
          response_model=Resultado,
          tags=["Operações Matemáticas"],
          status_code=status.HTTP_200_OK)
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}
