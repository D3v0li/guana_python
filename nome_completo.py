#crie um programa que mostre o nome completo de uma pessoa, 
#em seguida o primeiro e o ultimo nome separadamente
nome = str(input("Digite o nome completo de uma pessoa: ")).strip()
print(f"Nome completo: {nome}")
print(f"Primeiro nome: {nome.split()[0]}")
print(f"Último nome: {nome.split()[-1]}")