'''faça um algoritmi que leia o salario de um funcionário
e mostre seu novo salario com 15% de aumento'''
salario = float(input("Digite o salário do funcionário: "))
novoSalario = salario + (salario * 15/100)
print(f"""O funcionário que ganhava R$ {salario:.2f},
com o aumento de 15% passa a receber R$ {novoSalario:.2f}""")