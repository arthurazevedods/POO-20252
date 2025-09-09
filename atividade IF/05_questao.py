ladoA = float(input("Digite o lado A: "))
ladoB = float(input("Digite o lado B: "))
ladoC = float(input("Digite o lado C: "))

if (ladoA + ladoB > ladoC) and (ladoA + ladoC > ladoB) and (ladoB + ladoC > ladoA):
    if (ladoA == ladoB == ladoC):
        print("Equilátero")
    elif (ladoA == ladoB) or (ladoA == ladoC) or (ladoB == ladoC):
        print("Isósceles")
    else:
        print("Escaleno")
else:
    print("Não é triângulo")

#Entrada: 3, 4, 5 - Saída: Escaleno

#Entrada: 1, 2, 3 - Saída: Não é triângulo

#Entrada: 5, 5, 5 - Saída: Equilátero

#Entrada: 6, 6, 4 - Saída: Isósceles