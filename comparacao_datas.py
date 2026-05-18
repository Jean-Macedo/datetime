from datetime import datetime, timedelta

formato = '%d/%m/%Y %H:%M:%S'

data_inicio = datetime.strptime('25/01/2026 09:30:21', formato)
data_fim = datetime.strptime('06/04/2026 15:35:20', formato)

#comparar datas e pegar sua diferença
print(data_fim > data_inicio)
print(data_fim == data_inicio)
print(data_fim - data_inicio)

#somar dias ou horas para uma data
formato = '%d/%m/%Y %H:%M:%S'

data_inicio = datetime.strptime('25/01/2026 09:30:21', formato)
data_fim = datetime.strptime('06/04/2026 15:35:20', formato)
delta = timedelta(days= 10, hours= 2)
print(data_fim + delta)