tit = "\033[1;32m"
titulo = '''
==============
  POSSUI OU NÃO DESCONTO
==============
'''
print(f"{tit}{titulo}")
reset_cor = "\033[0m"
#entrada
try:
    idade = int(input("digite a sua idade: "))
    #regra de desconto
    if idade < 16 or idade >= 60:
        print("voce tem direito ao desconto")
    else:
        print("voce não tem direito ao desconto")
except ValueError:
    print("Entrada inválida. Por favor, digite apenas números inteiros.")
print(reset_cor)