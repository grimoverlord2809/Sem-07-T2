# Escreva um programa que leia um número inteiro entre 100 e 999, mostre quantos dígitos pares existem nesse número. Por exemplo: 245 tem 2 dígitos pares; 135 tem 0 dígitos pares; 134 tem 1 dígito par.

# entrada de dados 
def entrada():
    numero = int(input("Digite um número inteiro entre 100 e 999: "))
    return numero
# processamento dos dados
def processamento(numero):  
    # converter o número para string 
    numero_str = str(numero)
    # contagem de dígitos pares
    contagem_pares = 0
    # cada dígito do número é verificado para contar quantos são pares
    for digito in numero_str:
        # verificar se o dígito é par, usando o operador módulo para verificar se o dígito é divisível por 2
        if int(digito) % 2 == 0:
            contagem_pares += 1
    return contagem_pares
# saída de dados
def saida(contagem_pares):
    print(f"Total de dígitos pares: {contagem_pares}")
    
# função main para organizar o fluxo do programa
def main():
    numero = entrada()
    contagem_pares = processamento(numero)
    saida(contagem_pares)
    
if __name__ == "__main__":    
    main()