#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os

print('Calculadora----------\n\n')



def continuar():
    continuar = input('Deseja continuar? (s/n)').lower()
    while True:
        if continuar not in ['s','n']:
            print('Responda apenas com s ou n !')
            continuar = input('Deseja continuar? (s/n)').lower()
        else:
            break

    if continuar == 'n':
            parar = False
    else:
            parar = True
            os.system('cls')

    return parar        

rodar = True

while rodar:

    print('\n0 - Soma')
    print('1 - Subtração')
    print('2 - Multiplicação')
    print('3 - Divisão')
    print('4 - Exponenciação\n\n')

    dic_oper = {'0':'Soma','1':'Subtração','2':'Multiplicação','3':'Divisão','4':'Exponenciação'}
    operacao = input('Digite a opção desejada da operação: ')

    while True:
        if operacao not in ['0','1','2','3','4']:
            print('Opção não é valida, por favor escolha uma opção valida.\n\n')
            operacao = input('Digite a opção desejada da operação: ')
        else:
            break

    print(f'\n\n--------> Você escolheu a operação {dic_oper[operacao]}.\n\n')


    num1 = float(input('Informe o primeiro número: '))
    num2 = float(input('Informe o Segundo número: '))

    while True:
        if operacao == '3' and num2 == 0:
            print('Não podemos Dividir um número por zero, escolha outra opção!\n\n')
            num2 = float(input('Informe o Segundo número: '))
        else:
            break

    if operacao == '0':
        print(f'A soma de {num1} + {num2} é igual a {num1+num2}\n\n')
        rodar = continuar()

    if operacao == '1':
        print(f'A Subtração de {num1} - {num2} é igual a {num1-num2}\n\n')
        rodar = continuar()

    if operacao == '2':
        print(f'A Multiplicação de {num1} * {num2} é igual a {num1*num2}\n\n')
        rodar = continuar()

    if operacao == '3':
        print(f'A Divisão de {num1} / {num2} é igual a {num1/num2}\n\n')
        rodar = continuar()

    if operacao == '4':
        print(f'A exponenciação de {num1} ** {num2} é igual a {num1**num2}\n\n')
        rodar = continuar()


print('Obrigado por usar nossa caluldadora!!')


# In[ ]:




