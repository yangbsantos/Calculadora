print("===CALCULADORA DIGITAL===")
print("Operadores: +  -  *  / ")
n1 = float(input("Digite o primeiro numero: "))
op = input("Digite o operador que deseja: ")
n2 = float(input("Digite o segundo numero: "))
if op == "+":
    print("Resultado: ", n1+n2)
elif op == "-":
    print("Resultado:  ", n1-n2)
elif op == "*":
    print("Resultado: ", n1*n2)
elif op == "/":
    if n2 != 0:
        print("Resultado: ", n1/n2)
    else:
        print("Erro! Divisao por zero.")
else:
    print("Operacao invalida.")