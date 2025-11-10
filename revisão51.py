# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
numero = int(input("Digite algum número inteiro: "))
condicao1 = []
condicao2 = []
condicao3 = []
if numero % 2 == 0:
    condicao1 ="Par"
elif numero % 2 == 1:
    condicao1 ="Ímpar"
if numero >= 0:
    condicao2 = "Positivo"
else :
    condicao2 = "Negativo"
if numero % 5 == 0:
    condicao3 = "Multiplo de 5"
else:
    condicao3 = "Não é multiplo de 5"
print(f"O número digitado foi o {numero}, ele é {condicao1},{condicao2}, {condicao3}")

