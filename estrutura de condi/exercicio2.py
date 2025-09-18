try:
    numero = int(input("digite um numero inteiro: "))
    if numero % 2 == 0:
        print(f"O numero {numero} é PAR.")
    else:
        print(f"O numero {numero} é IMPAR.")
except ValueError:
    print("Entrada invalida. Digite apenas numeros inteiros.")