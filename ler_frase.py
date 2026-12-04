#crie um programa que leia uma frase pelo teclado e mostre
#quantas vezes tema letra a, em que posicao aparece a primeira e a ultima vez

frase = str(input("Digite uma frase: ")).strip().lower()
print(f"A letra 'a' aparece {frase.count('a')} vezes.")
print(f"A primeira letra 'a' aparece na posição {frase.find('a') + 1}.")
print(f"A última letra 'a' aparece na posição {frase.rfind('a') + 1}.")