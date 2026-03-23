# Escreva um programa que leia um número inteiro entre 10 e 99, mostre uma das mensagens, a seguir, conforme o número lido.

# Nenhum dígito é ímpar.
# Apenas um dígito é ímpar.
# Os dois dígitos são ímpares.


# entrada de dados
def entrada():
    numero = int(input("Digite um número inteiro entre 10 e 99: "))
    return numero
# processamento dos dados
def processamento(numero):
    # converter o número para string para facilitar a verificação dos dígitos
    numero_str = str(numero)
    # contagem de dígitos ímpares
    contagem_impares = 0
    # cada dígito do número é verificado para contar quantos são ímpares
    for digito in numero_str:
        # verificar se o dígito é ímpar usando o operador módulo para verificar se o dígito não é divisível por 2
        if int(digito) % 2 != 0:
            contagem_impares += 1
    # determinar a mensagem a ser exibida com base na contagem de dígitos ímpares
    if contagem_impares == 0:
        return "Nenhum dígito é ímpar."
    elif contagem_impares == 1:
        return "Apenas um dígito é ímpar."
    else:
        return "Os dois dígitos são ímpares."

# saída de dados
def saida(mensagem):
    print(f"{mensagem}")

# função main para organizar o fluxo do programa
def main():
    numero = entrada()
    mensagem = processamento(numero)
    saida(mensagem)

if __name__ == "__main__":    
    main()
