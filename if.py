while True:
    a = int(input('Entre com o valor de a: '))
    b = int(input('Entre com o valor de b: '))

    print('a == b',a == b)
    print('a != b',a != b)
    print('a >= b',a >= b)
    print('a > b',a > b)
    print('a <= b',a <= b)
    print('a < b',a < b)

    condicao = (a >= b) or (a != b)
    if condicao:
        print('Executou o if da condição')
    else:
        print('Executou o else da condição')


