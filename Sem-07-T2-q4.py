# Escreva um programa que leia a data de nascimento do usuário, e informa qual o seu signo. Considere exatamente:

# entrada de dados
def entrada():
    dia = int(input("Digite o dia do seu nascimento: "))
    mes = int(input("Digite o mês do seu nascimento: "))
    return dia, mes

# processamento dos dados
# essa funcao faz toda a logica para verificar o signo do usuário, usando uma série de ifs para comparar a data de nascimento com as datas correspondentes a cada signo, e retorna o signo correspondente ao usuário
def processamento(dia, mes):
    if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19):
        return "Áries"
    elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
        return "Touro"
    elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 21):
        return "Gêmeos"
    elif (mes == 6 and dia >= 22) or (mes == 7 and dia <= 22):
        return "Câncer"
    elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
        return "Leão"
    elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
        return "Virgem"
    elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
        return "Libra"
    elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
        return "Escorpião"
    elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
        return "Sagitário"
    elif (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19):
        return "Capricórnio"
    elif (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
        return "Aquário"
    else:
        return "Peixes"
    
# saída de dados


# a função saida recebe o signo como parâmetro e imprime na tela o signo correspondente ao usuário  
def saida(signo):
    print(f"Seu signo é: {signo}")    
# função main para organizar o fluxo do programa
def main():
    dia, mes = entrada()
    signo = processamento(dia, mes)
    saida(signo)
    
    
if __name__ == "__main__":    
    main()

