from datetime import datetime

#manipulação de datas
fmt = '%d/%m/%Y'
data = datetime(2026, 5, 15)
data = datetime.strptime('2026-05-15', '%Y-%m-%d')
print(data.strftime(fmt))