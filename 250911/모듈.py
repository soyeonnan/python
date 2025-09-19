"""
모듈( module )
모든 python파일
함수, 변수, 클래스 등등... 을 다른 pyrhon파일에 
import해서 사용 할 수 있음
"""

# 날짜 시간 관련 된 모듈
# datetime에서 이것저것이 있는데 time만 가져다 쓸거야

from datetime import datetime,date,time 
print( datetime.today() ) # 현재 날짜,시간 등등
print( datetime.today().year )
print( datetime.today().month )
print( datetime.today().day )
print( datetime.today().hour )
print( datetime.today().minute )
print( datetime.today().second )

print( date.today() )
a = date(2025,1,16)
print(a)

now = datetime.now()
print(now)
print( type(now) )

now2 = "2025-9-11 13:24:25"
format = now.strftime("%Y년 %m월 %d일 %A %H시 %M분")
print(format)

# 문자열을 날짜 형태로 변환
format = datetime.strptime(now2,"%Y-%m-%d %H:%M:%S")
print(format)
print(type(format))

import random
print( random.randint(0,10) )

