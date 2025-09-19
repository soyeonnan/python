import requests
from bs4 import BeautifulSoup

stocks = [
  {
    'name' : '하이닉스',
    'code' : '000660'
  },
  {
    'name' : '삼성전자',
    'code' : '035720'
  },
  {
    'name' : '카카오',
    'code' : '035720'
  }
]

# 종목 코드를 받아서 현재가와 거래량을 출력해주는 함수
def get_stock_info(code):
  response = requests.get(f'https://finance.naver.com/item/sise.naver?code={code}')
  soup = BeautifulSoup(response.content,"html.parser")
  print(f"현재가 : {soup.select('#_nowVal')[0].text}")
  print(f"거래량 : {soup.select('#_quant')[0].text}")

  현재가 = soup.select('#_nowVal')[0].text
  거래량 = soup.select('#_quant')[0].text

  print(f"현재가 : {현재가}")
  print(f"거래량 : {거래량}")

  현재가 = 현재가.replace(',','')
  거래량 = 거래량.replace(',','')

  return 현재가,거래량

f = open('주식정보.csv','w')
f.write('종목명, 현재가, 거래량\n') # 쉼표로 구분 된 파일

for stock in stocks:
  print(f"==={stock['name']}===")
  get_stock_info(stock['code'])
  현재가, 거래량 = get_stock_info(stock['code'])
  f.write(f"{stock['name']},{현재가},{거래량}\n")

f.close()