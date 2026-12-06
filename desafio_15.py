'''script que pergunte a quantidade de km percorrido por um carro
alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço
a pagar sabendo que o carro custa R$60 por dia e R$0,15 por km rodado.'''

quantidade_km = float(input("Digite a quantidade de km percorrido: "))
quantidade_dias = float(input("Digite a quantidade de dias alugado: "))
preco_total = (quantidade_dias * 60) + (quantidade_km * 0.15)
print(f"O preço total a pagar é de R$ {preco_total:.2f} ")