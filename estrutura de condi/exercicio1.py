def main():
    """
    Função principal para solicitar dois números e realizar a divisão.
    Lida com erros de entrada inválida ou divisão por zero.
    """
    try:
        n1 = float(input("Entre com o primeiro valor: "))
        n2 = float(input("Entre com o segundo valor: "))
        
        resultado = n1 / n2

    except ValueError:
        print("\nErro: Entrada inválida. Por favor, digite apenas números.")
        print("Execute o programa novamente.")

    except ZeroDivisionError:
        print("\nErro: Divisão por zero não é permitida.")
        print("Execute o programa novamente.")
        
    else:
        print(f"\nO resultado de {n1} dividido por {n2} é igual a {resultado}")

    finally:
        print("\nFim do programa.")

if __name__ == "__main__":
    main()