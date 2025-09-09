idade = int(input("Digite a idade:"))

if(idade >= 0 and idade <= 12):
    print("Criança")
elif(idade > 12 and idade <= 17):
    print("Adolescente")
elif(idade > 17 and idade <= 59):
    print("Adulto")
elif(idade > 59):
    print("Idoso")
else:
    print("Essa idade não existe")

