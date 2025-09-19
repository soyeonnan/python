import requests
import json
from datetime import datetime
from multiprocessing.dummy import Pool as ThreadPool
# 코인 정보를 받아오는게 순차적으로 처리되다보니 느림
# 코인 정보 받아오는 구조를 병렬처리 하도록 멀티쓰레딩

response = requests.get('https://crix-api-cdn.upbit.com/v1/crix/candles/minutes/30?code=CRIX.UPBIT.KRW-BTC&count=20&to=2025-09-12T04%3A00%3A00Z&timestamp=1757649670474')

coinData = response.content
coinData = json.loads(coinData)

print(coinData)
print(type(coinData))
print(len(coinData))

for data in coinData:
  print(data['highPrice'])
  date_str = datetime.fromtimestamp(data['timestamp']/1000).strftime('%Y-%m-%d %H:%M:%S')
  print(date_str)

coins = [
  {
    'name' : '비트코인',
    'code' : 'BTC'
  },
  {
    'name' : '이더리움',
    'code' : ' ETH'
  },
  {
    'name' : '엑스알피',
    'code' : 'XRP'
  },
  {
    'name' : '솔라나',
    'code' : 'SOL'
  },
  {
    'name' : '도지',
    'code' : 'DOGE'
  },
  
]

def  get_coin_info(code):
  url = f'https://crix-api-cdn.upbit.com/v1/crix/candles/minutes/30?code=CRIX.UPBIT.KRW-{code}&count=20&to=2025-09-12T04%3A00%3A00Z&timestamp=1757649670474'
  response = requests.get(url)

  coinData = json.loads(response.content)
  print( coinData[0]['tradePrice'] )

  return coinData[0]['tradePrice']

# for coin in coins:
#   get_coin_info(coin['code'])
  
pool = ThreadPool(5) # 사용 할 쓰레드 수

data = ['BTC','ETH','XRP','SOL','DOGE']

# map함수가 data에 있는 목록들을 get_info_coin_info 함수로 보내서 
# 처리를 하는데 -> 병렬로 실행
result = pool.map(get_coin_info,data)

pool.close()
pool.join()

print(result)

  






  