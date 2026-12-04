#crie um programa que leia o nome de uma pessoa e diga se tem silva no nome
nome = str(input("Digite o nome de uma pessoa: ")).strip()
print("silva" in nome.lower())