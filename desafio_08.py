'''escreva um programa que leia um valor em metros e converta para centimetros e milimetros'''
metros = float(input("Digite um valor em metros: "))
centimetros = metros * 100
milimetros = metros * 1000
print(f"{metros} metros é igual a {centimetros:.2f} centímetros e {milimetros:.2f} milímetros.")