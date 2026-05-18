# Criando datas com módulo datetime
# datetime(ano, mês, dia)
# datetime(ano, mês, dia, horas, minutos, segundos)
# datetime.strptime('DATA', 'FORMATO')
# datetime.now()

#pytz
# Instalando o pytz
# pip install pytz types-pytz

#timezone
# from pytz import timezone

from datetime import datetime
from pytz import timezone

# forma simples de criar data
data = datetime(2026, 5, 15, 7, 49, 26)
print(data)

# como transformar uma str em uma data
data_str = '2026-05-15 7:49:26'
formato_str = '%Y-%m-%d %H:%M:%S'

data_ = datetime.strptime(data_str, formato_str)
print(data_)

#data no formato brasileiro
data_br = '15-05-2026 7:49:26'
formato_br = '%d-%m-%Y %H:%M:%S'

databr_ = datetime.strptime(data_br, formato_br)
print(databr_)

#data em tempo real
datanow = datetime.now()
print(datanow)

#data em tempo real em lugar específico do mundo
datanowzone = datetime.now(timezone('Asia/Tokyo'))
print(datanowzone)