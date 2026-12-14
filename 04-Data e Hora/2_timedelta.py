from datetime import datetime, timedelta

tempo_pequeno = 60
tempo_medio = 75
tempo_grande = 3
data_atual = datetime.now()

tipo_carro = input(' Qual o tamanho do carro: ').upper()

if tipo_carro == 'P':
    data_estimada = data_atual + timedelta(minutes =  tempo_pequeno)
    print(f'Veículo chegou as {data_atual} e terá serviço executado até {data_estimada}.')

elif tipo_carro == 'M':
    data_estimada = data_atual + timedelta(minutes =  tempo_medio)
    print(f'Veículo chegou as {data_atual} e terá serviço executado até {data_estimada}.')

else:
    data_estimada = data_atual + timedelta(days =  tempo_grande)
    print(f'Veículo chegou as {data_atual} e terá serviço executado até {data_estimada}.')
