# import 패키지.module1
# import 패키지.mocule2
import 패키지

# print( 패키지.module1.add(10,20) )
# print( 패키지.module2.mul(10,20) )

print(__name__)
print( 패키지.add(10,20) )
print( 패키지.mul(10,20) )
obj = 패키지.A()
print( obj.test() )

# 예외처리
'''
try:
  예외 발생 될 가능성이 있는 코드
except:
  예외가 발생하면 실행 할 코드
finally:
  항상 실행하는 코드
'''

try:
  a = 4/0
except ZeroDivisionError as e: # e는 변수명
  print("0 나누기 안 됨")
else: # 예외 발생이 안 할 때 실행 할 코드
  print("zzz")
finally:
  print("항상 실행")

a = 5
if a >=10:
  pass   # 쓸게 없는데 비워 둘 순 없을 때 pass를 사용