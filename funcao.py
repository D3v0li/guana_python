#crie um programa que leia o nome completo de uma pessoa e peça
#o nome com todas as letras maiusculas o nome com todas as letras minusculas
#quantas letras ao todos sem os espaços quantas letras tem o primeiro nome

nome = str(input("Digite seu nome completo: "))
print("Analisando seu nome...")
print(f"Seu nome em maiúsculas é: {nome.upper()}")
print(f"Seu nome em minúsculas é: {nome.lower()}")
print(f"Seu nome tem {len(nome.replace(' ', ''))} letras")
print(f"Seu primeiro nome tem {len(nome.split()[0])} letras")