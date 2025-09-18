# Define as cores
tit = "\033[1;32m"
reset_cor = "\033[0m"

# Título
titulo = '''
==============
NUMEROS CONSECUTIVOS
'''
print(f"{tit}{titulo}")
# ENTRADA
try:
    n1 = int(input("digite o primeiro número inteiro: "))
    n2 = int(input("digite o segundo número inteiro: "))
    n3 = int(input("digite o terceiro número inteiro: ")) # Corrigi o texto aqui

    # o bloco ta dentro do try
    if n2 == n1 + 1 and n3 == n2 + 1:
        print("são números consecutivos")
    else:
        print("não são números consecutivos")
    
# Mensagem de erro caso a entrada não seja um número
except ValueError:
    print("Entrada inválida. Por favor, digite apenas números inteiros.")

# Reseta a cor no final
print(reset_cor)