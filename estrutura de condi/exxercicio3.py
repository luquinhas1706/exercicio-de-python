# Define as cores
tit = "\033[1;32m"  # Verde e negrito
reset_cor = "\033[0m" # Reseta a cor

# Título
titulo_texto = '''
==============
VERIFICADOR DE NUMEROS REPETIDOS
'''
print(f"{tit}{titulo_texto}")

# Entrada de dados dentro de um bloco de tratamento de erro
try:
    n1 = int(input("digite o primeiro número: "))
    n2 = int(input("digite o segundo número: "))
    n3 = int(input("digite o terceiro número: "))
    n4 = int(input("digite o quarto número: "))

    # Criação da lista com os números digitados
    numeros = [n1, n2, n3, n4]

    # Lógica para verificar números repetidos
    # Compara o tamanho da lista original com o tamanho de um conjunto (set)
    # criado a partir da lista. Um 'set' não permite itens duplicados.
    if len(numeros) != len(set(numeros)):
        print("há numeros repetidos")
    else:
        print("não há numeros repetidos")

# Mensagem de erro caso a entrada não seja um número
except ValueError:
    print("Entrada inválida. Por favor, digite apenas números inteiros.")

# Reseta a cor no final
print(reset_cor)


