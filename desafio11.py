'''faça um programa que leia a largura e altura de uma parede em metros.
Calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que
cada litro de tinta pinta uma área de 2m quadrados'''
largura = float(input("Qual a largura da parede: "))
altura = float(input("Qual a altura da parede: "))
area = largura * altura
tinta = area / 2
print(f"""A área da parede é de {area:.2f}m² 
e você precisará de {tinta:.2f} litros de tinta para pintá-la.""")