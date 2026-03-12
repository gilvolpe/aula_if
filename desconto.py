genero = input('Entre com o genero (M/F)? ')
idade  = int(input('Qual a sua idade? '))
compra = float(input('Valor da compra? '))
vip    = input('É vip?')
desconto = 0

if idade > 70:
    desconto = desconto + 15
if idade >= 50 and idade <= 70:
    desconto = desconto + 10
if idade >= 30 and idade < 50:
    desconto = desconto + 5
if vip == 'S':
    desconto = desconto + 5
if compra >= 500:
    desconto = desconto + 5

print('O percentual de desconto é de: ',desconto)
valor_liquido = compra - compra*desconto/100
print('O valor de pagamento é de: ',valor_liquido)

