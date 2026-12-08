import random

def validar(cpf):

    if len(cpf) == 11:

        list_numb = [10, 9, 8, 7, 6, 5, 4, 3, 2]
        contador = 0
        soma_digito_1 = 0

        for i in list_numb:
            soma_digito_1 += i * int(cpf[contador])
            contador += 1

        resto_soma = soma_digito_1 % 11

        if resto_soma < 2:
            Primeiro_digito = 0
        else:
            Primeiro_digito = 11 - resto_soma


        list_numb.insert(0, 11)

        contador_2 = 0
        soma_digito_2 = 0

        if Primeiro_digito == int(cpf[9]):

            for peso in list_numb:
                soma_digito_2 += peso * int(cpf[contador_2])
                contador_2 += 1

        else:
            return "CPF Invalido!!"


        resto_soma_2 = soma_digito_2 % 11

        if resto_soma_2 < 2:
            segundo_digito = 0
        else: 
            segundo_digito = 11 - resto_soma_2

        if segundo_digito == int(cpf[10]):
            return True

        else:
            return False


        


    return False

def gerar():

    while True:

        numeros = []

        for i in range(11):
            numero = str(random.randint(0, 9))
            numeros.append(numero)

        cpf_valido = "".join(numeros)

        resultado = validar(cpf_valido)

        if resultado == True:
            return cpf_valido