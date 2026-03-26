from os import system
from datetime import datetime, timedelta


system('cls')
try:
    Investimento = input('Escolha CDB ou LCI')
    capital = float(input('Capital inicial'))
    taxa = float (input('Taxa de juros mensal:'))
    prazo = int(input('Quantidade de meses:'))
    montante = capital*(1+taxa/100)**prazo
    hoje = datetime.now()
    vencimento = hoje + timedelta(days=30*prazo)
   
    
except ValueError:
    print('Entrada invalida!')
    print('Insira valores numericos para o capital, taxa de juros e meses /n Pressione Enter')
   
    
else:
 
    print(f'\nCapital inical: R$ {capital}')
    print(f'Taxa de juros:{taxa} % ao mes')
    print(f'Numero de meses: {prazo} meses')
    print(f'\nMontante final: R$ { montante:.2f}')
    print(f'Data de vencimento: {vencimento.strftime("%d/%m/%Y")}')
    print(f'Data da aplicação: {hoje.strftime("%d/%m/%Y")}')
    print('Pressione Enter para sair')