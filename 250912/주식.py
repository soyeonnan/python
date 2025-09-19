# 주식정보 가져오기 
import requests
from bs4 import BeautifulSoup

import urllib.request #url을 다운받아서 이미지를 저장할 수 있게 해주는 함수가 내장되어 있어서 import 해줘야 함 ! 

# 응답 데이터 저장할 변수 설정 // 요청메서드 () 안에 url 넣어주면 됨 
# 응답 데이터가 respose에 객체로 들어가 있음 
response = requests.get('https://finance.naver.com/item/sise.naver?code=000660')

# # 헤더 말고 본 내용만 꺼내기 ( 페이지에 있는 html이 다 들어온거임 ) => 근데 깔끔하게 들어오지 않음
# print( response.content )

# 수프한테 정리해달라고 시키는거 ( html 형식으로 변환해줘!)
soup = BeautifulSoup(response.content, 'html.parser')
# print(soup)

# find_all() => 원하는 부분을 추출해줘! 
# find_all은 다 찾기 때문에 원하는 부분만 찾기 어려우니, 뒤에 id로 추출해주면 됨 ( id : 속성 값 )
# 우리가 필요한건 현재 매매가임, list 형태를 벗겨내고 해당 태그만 추출할 수 있도록 slice 작업해줌 [0]
# text가 태그 안에 있는 text만 추출해줌 
현재가 = soup.find_all('strong', id='_nowVal')[0].text
print( f"하이닉스 현재가 = {현재가}" )

# 위의 경우는 id로 뽑아서 큰 불편함이 없음, 
# 다른 경우를 살펴볼 거임! 
# 거래량 뽑기 (id가 아니라 class를 이용해서 뽑는 경우)
# 그냥 class를 써버리면 클래스 생성 예약어가 되어버림! => class_

# print( soup.find_all('span', class_='tah p11') )
# 문제점 ! 속성 값을 이용하더라도 동일한 속성을 가진 태그가 여러개라면
# 정확하게 원하는 데이터만 추출하기가 힘들어짐 

# css의 선택자를 이용해서 추출도 가능함 (. , #)
print(f"거래량 = {soup.select('#_quant')[0].text}" )

# 이제 주가 그림 뽑아볼거임!
# 이미지니까 # 태그로 선택자 설정하기! 
# 값을 꺼낼 땐 text로 꺼낸다면 이미지로 src로 뽑아낼 수 있는데, 
# ['속성명'] => 속성에 해당하는 값만 추출할 수 있음 
print( soup.select("#img_chart_area")[0]['src'])

# 가져온 이미지를 다운해 보려고 함 
# 변수에 잘 옮겨 담아주고 => import를 할거임 (import urllib.request)
img_url = soup.select("#img_chart_area")[0]['src']

# 애가 그 내장 함수임! urllib.request.urlretrieve(url, '파일명.png')
urllib.request.urlretrieve(img_url, '하이닉스.png')

