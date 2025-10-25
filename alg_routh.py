def verificarNuloVazio(vetor):
    cont  = 0
    for elem in vetor:
        if elem == None or elem == 0:
            cont = cont + 1
    if cont == len(vetor):
        raise Exception("Os coeficientes não podem ser todos nulos ou vazios")

def lerNumerador(num): 
    try:
        print("\nInsira a seguir os coeficientes dos termos do numerador da funcao de transferencia. Comecando pelos de maior grau.")
        print("- Para PARAR a leitura insira algum caracter nao numerico.")
        cont = 0
        while (True):
            print(f"{cont+1}° termo", end=": ")
            cont = cont + 1
            num.append(float(input()))
            if cont == 1 and num[0] == 0: 
                print("Insercao recursada! O primeiro termo nao pode ser nulo.")
                num.clear()
                cont = 0
    except:
        verificarNuloVazio(num)
        return
    
def lerDenominador(den): 
    try:
        print("\nInsira a seguir os coeficientes dos termos do denominador da funcao de transferencia. Comecando pelos de maior grau.")
        print("- Para PARAR a leitura insira algum caracter nao numerico.")
        cont = 0
        while (True):
            print(f"{cont+1}° termo", end=": ")
            cont = cont + 1
            den.append(float(input()))
            if cont == 1 and den[0] == 0: 
                print("Insercao recursada! O primeiro termo nao pode ser nulo.")
                den.clear()
                cont = 0    
    except:
        verificarNuloVazio(den)
        return
    
def exibirListaCoeficientes(num, den):
    print(f"\nNumerador: {num}")
    print(f"Denominador: {den}")

def exibirEqCaracteristica(den): 
    print("\nEquacao caracteristica do denominador: ")
    for i in range(len(den)):
        if i == len(den)-1 and den[i] != 0: # ultimo termo
            print(f"{den[i]}", end=" ")
        elif den[i] != 0:
                print(f"{den[i]}*s^{(len(den)-1-i)}", end=" ")

        if (i+1) < len(den):
            if den[i+1] > 0:
                print("+ ", end="")
    print("= 0")

def verificarPositividade(den):
    cont  = 0
    for i in den:
        if i == 0 and den[len(den)-1] != 0:
            print("\nCLASSIFICACAO: O sistema eh instavel. Presenca de coeficientes nulos no denominador.")
            return False
        elif i < 0:
            cont = cont +1
    if cont > 0 and cont < len(den):
        print("\nCLASSIFICACAO: O sistema eh instavel. Existem coeficientes positivos e negativos no denominador.")
        return False
    return True

def geraMatrizCoefientes(den):
    print("\nGerando a Matriz dos Coeficientes:")

    matriz = []
    for i in range(len(den)):
        matriz.append([f"s^{(len(den)-1-i)}"])

    for i in range(0, len(den), 2):
        matriz[0].append(den[i])
        if (i+1) == len(den):
            matriz[1].append(0.00)
        else:
            matriz[1].append(den[i+1])

    for i in range(2, len(matriz), 1):
        vazios = len(matriz[0]) - len(matriz[i])
        for _ in range(vazios):
            matriz[i].append(0.00)
    
    return matriz

def imprimirMatriz(matriz):
    print()
    for linha in matriz:
        print("[", end="  ")
        for elem in linha:
            if type(elem) == float:
                print(f"{elem:.2f}", end="  ")
            else:
                print(elem, end="  ")
        print("]")

def preencherMatriz(matriz):
    print("\nCalculando...")
    for y in range(2, len(matriz), 1):
        for x in range(1, len(matriz[y]), 1):
            if (x+1) == len(matriz[y]):
                break
            if (matriz[y-2][x+1] == 0) and (matriz[y-1][x+1] == 0):
                return
            else:
                if matriz[y-1][x] == 0: # evita divisao por zero
                    matriz[y-1][x] = pow(10,-6)
                valor = ((matriz[y-1][x] * matriz[y-2][x+1]) - (matriz[y-2][x] * matriz[y-1][x+1])) / matriz[y-1][x]
                if (valor == 0):
                    matriz[y][x] = pow(10,-6) # epsilon
                else:
                    matriz[y][x] = valor
            imprimirMatriz(matriz)

def analiseColuna1(matriz, estavel):
    cont = 0
    anterior = matriz[0][1]
    for i in range(1, len(matriz), 1):
        if (anterior > 0 and matriz[i][1] < 0) or (anterior < 0 and matriz[i][1] > 0):
            cont = cont +1
            estavel = False
        anterior = matriz[i][1]
    return [estavel, cont]

def polosSobreEixo(matriz):
    for linha in matriz:
        cont = 0
        for i in range(1, len(linha), 1):
            if linha[i] != 0.00 and linha[i] != pow(10,-6):
                break
            else:
                cont = cont +1 
        if cont == len(linha)-1:
            return True
    return False

def main():
    print("\n------------ IMPLEMENTACAO DO CRITERIO DE ROUTH -------------")
    print("Obs: metodo aplicavel apenas para funcoes de transferencias de sistemas de malha fechada")

    num = []
    den = []
    lerNumerador(num)
    lerDenominador(den)
    exibirListaCoeficientes(num, den)
    exibirEqCaracteristica(den)
    print("\n-------------------------------------------------------------")

    # aplicando o metodo
    estavel = verificarPositividade(den)
    matriz = geraMatrizCoefientes(den)
    imprimirMatriz(matriz)
    preencherMatriz(matriz)

    #conclusoes
    [estavel, polos] = analiseColuna1(matriz, estavel)
    limitado = polosSobreEixo(matriz)
    print("\n-- CONCLUSOES ------------------------------------------------")
    if (limitado == False):
        print(f"- SISTEMA ESTÁVEL: {estavel}")
    else:
        print("- SISTEMA É MARGINALMENTE ESTÁVEL (pólos sobre o eixo complexo)")
    print(f"- QUANT. PÓLOS NO SEMI-PLANO POSITIVO: {polos} \n\n")

if __name__ == "__main__":
    main()