"""5. Faça um Programa que converta metros para centímetros."""
"""6. Faça um Programa que peça o
raio de um círculo, calcule e mostre sua área."""
"""7. Faça um Programa que calcule a área de um quadrado, 
em seguida mostre o dobro desta área para o usuário."""
def conversor_metros_para_cm():
    metros = float(input('Metros: '))
    centimetros = metros * 100
    print(f'{metros} m = {centimetros} cm') 

def calcula_area_circulo():
    raio = float(input('Informe o raio de um círculo: '))
    area = float((raio ** 2) * 3.14)  # (A = π r²) pi=3,1415
    print(f'Com um círculo de raio {raio} temos um círculo de área {area}.')    

def area_dobrada_do_quadrado():
    a = float(input('Informe a área de quadrado: '))
    r = (a * 2) * 2
    print(f'O dobro da área do quadrado é : {r} ')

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

#iniciar Menu
menu()

conversor_metros_para_cm()
calcula_area_circulo()