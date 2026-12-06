'''crie um programa que mostre quanto de dinheiro uma pessoa tem na carteira
e calcule quantos dólares ela pode comprar com esse dinheiro.'''
dinheiro=float(input("Digite quantos reais você tem na carteira: "))
dolares=dinheiro/5.70
print(f"Com R$ {dinheiro:.2f} você pode comprar US$ {dolares:.2f}")