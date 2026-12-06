'''script que converta uma temperatura digitada em Celsius para Fahrenheit.
celcius = float(input("Digite a temperatura em grau Celcius: "))
fahreinheit = (celcius * 9/5) + 32
print(f"""A temperatura de {celcius:.2f}°C 
corresponde a {fahreinheit:.2f}°F""")
'''

#script que converta uma temperatura digitada em Fahrenheit para Celsius.
fahreinheit = float(input("Digite a temperatura em grau Fahreinheit: "))
celcius = (fahreinheit - 32) * 5/9
print(f"""A temperatura de {fahreinheit:.2f}°F
corresponde a {celcius:.2f}°C""")