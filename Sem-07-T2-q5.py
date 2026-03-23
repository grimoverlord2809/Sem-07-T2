# Escreva um programa que leia três números por parâmetro e mostre na tela em ordem crescente.
# usar funcao min ou max para resolver o problema
#entrada de dados 
# saida deve vim uma abaixo da outra 
def entrada():
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))
    num3 = int(input("Digite o terceiro número: "))
    return num1, num2, num3
#processamento dos dados
def processamento(num1, num2, num3):
    menor = min(num1, num2, num3)
    maior = max(num1, num2, num3)
    meio = num1 + num2 + num3 - menor - maior
    return menor, meio, maior
#saida de dados
def saida(menor, meio, maior):
    print(f"{menor}\n{meio}\n{maior}")
    
    
def main():
    num1, num2, num3 = entrada()
    menor, meio, maior = processamento(num1, num2, num3)
    saida(menor, meio, maior)

if __name__ == "__main__":    main()
