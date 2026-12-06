'''programa que leia um numero inteiro e mostre a tabuada desse numero'''
numero=int(input("Digite um número: "))
print(f" A tabuada do {numero} é: ")

for i in range(1,11):
    resultado=numero*i
    print(f"{numero} x {i} = {resultado}")