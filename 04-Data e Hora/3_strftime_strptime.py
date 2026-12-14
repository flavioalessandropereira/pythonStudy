from datetime import datetime

data_hora_atual = datetime.now()
data_hora_string = '2026-10-19 08:32'
mascara_ptbr =  "%d/%m/%y %H:%M %a"
mascara_en = "%Y-%m-%d %H:%M"

print("Padrao Americano: ",data_hora_atual)

print("Formatando como BR: ",data_hora_atual.strftime(mascara_ptbr))

data_convertida = datetime.strptime(data_hora_string, mascara_en)

print("Data convertida de string: ",data_convertida)
print(type(data_convertida))