'''faça um programa que leia algo pelo teclado e mostre na tela o seu tipo 
primitivo e todas as informações possiveis sobre ele.'''
palavra=input("Digite algo: ")
print(f"O tipo primitivo desse valor é {type(palavra)}")
print(f"É alfabético? {palavra.isalpha()}")
print(f"É numérico? {palavra.isnumeric()}")
print(f"É alfanumérico? {palavra.isalnum()}")
print(f"Está em maiúsculas? {palavra.isupper()}")
print(f"Está em minúsculas? {palavra.islower()}")
print(f"Está capitalizada? {palavra.istitle()}")