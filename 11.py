from funcao5 import conversor_metros_para_cm
from funcao6 import calcula_area_circulo
from funcao7 import area_dobrada_do_quadrado 

def menu():
    while True:
        print('\n -- Menu de Opções')
        print('1- Converter metros para centimetros')
        print('2- Calcular área do círculo')
        print('3- Area dobrado do quadrado')
        print('0 - Sair')

        opcao = input('Escolha uma opção')
        if opcao == '1':
            conversor_metros_para_cm()
        elif opcao == '2':
            calcula_area_circulo()
        elif opcao == '3':
            area_dobrada_do_quadrado()
        elif opcao == '0':
            print('Saindo do programa. Até logo !')
            break
        else:
            print('Opção inválida! - Tente novamente.')

if __name__== "__main__":
    menu()

