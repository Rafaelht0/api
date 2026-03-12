from fastapi import FastAPI

app = FastAPI()

@app.get("/calculadora")

def calcular(a: int, b: int, operacao: str):

    if operacao == "soma":
        resultado = a+b

    elif operacao == "subtracao":
        resultado = a-b

    elif operacao == "multiplicacao":
        resultado = a*b
    
    elif operacao == "divisao":
        if b == 0:
            return {"erro": "divisao por 0 não esta disponivel"}
        resultado = a / b

    else:
        return {"erro": "escreva uma operação valida"}
    

    return {
        "numero1": a,
        "numero2": b,
        "operacao": operacao,
        "resultado": resultado
        
    }
    


    


    

