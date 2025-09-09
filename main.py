from math import *

def leitor (arquivo):

    valores = {}

    with open(arquivo, "r") as arquivo:
        for linha in arquivo:
            if linha.strip() == "" :
                continue

            nome, valor = linha.split("=")
            nome = nome.strip()
            valor = valor.strip()

            if nome == "maxIteracoes" :
                valores [nome] = int(valor)
            elif nome == "funcao" :
                valores[nome] = valor
            else :
                valores[nome] = float(valor)

    return valores["a"], valores["b"], valores["precisao"], valores["maxIteracoes"], valores["funcao"]

def bisseccion (a, b, precisao, maxIteracoes, funcao):

    k = 0
    if fabs(a - b) <= precisao :
        print(f"{a} é o resultado.")
    else :
        while fabs(a - b) >= precisao and k < maxIteracoes:
            k = k + 1
            finicio = funcao(a)
            meio = (a + b) / 2
            fmeio = funcao(meio)

            if finicio * fmeio < 0 :
                b = meio
            else :
                a = meio
    return a, b, k

def main():

    a, b, precisao, maxIteracoes, funcao_str = leitor("dados.txt")

    funcao = lambda x: eval(funcao_str)

    print("Calculando...")
    a, b, k = bisseccion(a, b, precisao, maxIteracoes, funcao)
    print(f"K: {k}")
    print(f"Intervalo: {a} e {b}")

    return 0

main()