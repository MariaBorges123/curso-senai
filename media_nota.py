nota1 = int(input("Digite a nota 1: "))
nota2 = int(input("Digite a nota 2: "))
nota3 = int(input("Digite a nota 3: "))

media = (nota1 + nota2 + nota3)/3

if media >= 70:
    print("Aprovado!")
elif media > 50 and media < 69:
    print("Recuperação")
else:
    print("Reprovado")
