'''faça um programa que leia o preço de um produto
e mostre o novo preço com 5% de desconto'''
precoProduto = float(input("Digite o preço do produto: "))
novoPreco = precoProduto - (precoProduto * 5/100)
print(f"""O produto que custava R$ {precoProduto:.2f}, 
com desconto de 5% vai custar R$ {novoPreco:.2f}""")