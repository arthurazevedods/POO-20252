print("CONVERTA UMA NOTA NÚMERICA PARA O CONCEITO DE A-F")
nota = float(input("Digite a nota:")) #nota  = 5.5

if(nota >= 9.0):
    print("A")
elif(nota >= 7.5):
    print("B")
elif(nota  >= 6.0):
    print("C")
elif(nota >= 4.0):
    print("D")
else:
    print("F")
