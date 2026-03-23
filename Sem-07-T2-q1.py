# Escreva um programa que leia o nome e o estado civil de uma pessoa, considere apenas “1” para casado e “2” para solteiro. Se a pessoa for casada, leia, também, o nome do cônjuge. Mostre quantos caracteres no total existem no(s) nome(s) lido(s).

# entrada de dados 
def entrada():
    # usuario digita o nome da pessoa
    nome = input("Digite o nome da pessoa: ").strip()
    # usuario digita o estado civil da pessoa
    estado_civil = int(input("Digite o estado civil (1 para casado, 2 para solteiro): "))
    # se a pessoa for casada, usuario tem que digitar nome do cônjuge caso contrário o programa retorna nada para o nome do cônjuge
    if estado_civil == 1:
        # ler o nome do cônjuge
        nome_conjuge = input("Digite o nome do cônjuge: ").strip()
        # a função retorna o nome da pessoa, o estado civil e o nome do cônjuge ou se for casada e nada se for solteira
        return nome, estado_civil, nome_conjuge
    else:
        return nome, estado_civil, None
# processamento dos dados

# essa funcao verifica se a pessoa é casada ou solteira, e se for casada
def processamento(nome, estado_civil, nome_conjuge):
    if estado_civil == 1:
        # nessa parte o programa calcula o total de caracteres do nome da pessoa + nome do cônjuge
        total_caracteres = len(nome) + len(nome_conjuge)
    else:
        # se a pessoa for solteira, o programa calcula o total de caracteres do nome da pessoa
        total_caracteres = len(nome)
    return total_caracteres
# saída de dados

# essa parte do programa imprime o total de caracteres do nome da pessoa e do nome do cônjuge 
# se for solteira o programa imprime o total de caracteres do nome da pessoa solteira
def saida(total_caracteres):
    print(f"Total de caracteres: {total_caracteres}")
    
    # a função main organiza o fluxo do programa, chamando as funções de entrada, processamento e saída de dados
def main():
    nome, estado_civil, nome_conjuge = entrada()
    total_caracteres = processamento(nome, estado_civil, nome_conjuge)
    saida(total_caracteres)
    
if __name__ == "__main__":    
    main()