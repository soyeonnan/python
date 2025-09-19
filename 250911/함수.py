"""
함수 기본 문법
def 함수이름(매개변수) :
   코드
   return 리턴값
"""

def print_msg():
  print("hello")
  print("python")

print_msg() # 호출만 하면 작동 됨(함수에 print가 있어서)


def add(x,y): 
  print(f"x:{x} , y:{y}") 
  return x+y

print(add(10,20))
print( add(y=10, x=20) ) # 직접 지정해서 값을 보내 줄 수 있음
add(y=10, x=20) # 이렇게 보낼 수 있음

def ada(x=123,y=345): # def add(x=123,y+345): -> 이렇게 초기값을 설정 해 줄 수 있음 
  print(f"x:{x} , y:{y}") 
  return x+y

print(ada(10,20))
print( ada(y=10, x=20) ) # 직접 지정해서 값을 보내 줄 수 있음
ada(y=10, x=20) # 이렇게 보낼 수 있음
ada(x = 10) # 이렇게 값이 변경 됨

def add2(*args):
  print("="*20)
  print(args)
  print(type(args)) # 튜플로 들어감

add2(1,2,3)

def info(**kwargs): # 키워드 매개변수
  print("-"*20)
  print(kwargs)

info(name="홍길동",age=20, gender="m") # 딕셔너리 형태로 들어감(키,벨류)

def test() :
  return 10,20

print(test())

# 할당해서 값을 넣어주는 방식(자바에선 return값을 2개를 지정 못 함(?))
def test() :
  return 10,20

x,y = test() 
print(x,y)

# def test2(x):
#   total = 20
#   total = total - x

# test2(10)
# print(total) -> total은 함수 내에서만 실행되기 때문에 외부에서 사용 못 함


# total = 20 -> 이것 또한 total이 외부네 있어서 내부에서 작동이 안 되는 거임
# def test2(x):
#   total = total - x

# test2(10)
# print(total)

total = 20 
def test2(x):
  global total # 외부 지역변수를 내부에서 쓸 수 있도록 global을 걸어줌
  total = total - x

test2(10)
print(total)


def add(a,b):
  return a+b
# 람다
# 함수명 = lambda 매개변수 : 리턴값
result = lambda a,b : a+b
print(result(10,20))


def msg():
  print("zzzzz")

def call_msg(func):
  func() # 뭐든 넣을 수 있음 

# call_msg(123123) -> 이건 사용을 못 함 
print("="*20)
call_msg( msg )


def msg():
  print("zzzzz")

def call_msg(i,func):
  for _ in range(i):
    func() 
print("-"*20)
call_msg( 5, msg )

# =============================

num = [1,2,3,4,5]

def is_even(n):
  return n % 2 == 0
# num에 있는 숫자들 중에서 짝수인것만 모아봄

result = filter(is_even, num) # 모아 둘 함수를 만듦
# is_even은 콜백함수 , num은 리스트
# 리스트에 있는 값들을 하나하나 보내서 실행을 시킴
print(list(result))


def po(n):
  return n*n
result = map(po, num) # 함수의 결과를 다 반영해서 결과를 리턴해줌
print(list(result))

# =================
# 데코레이터

# 중첩 함수  -> 함수 안에 함수가 있는 거
# 함수 내부에 새로운 함수를 정의
# 정의한 영역에서만 호출 가능
def outer_func():
  print("outer_func!!!!!")

  def inner_func():
    return "inner func!!!!" # outer함수 내부에서만 호출 가능
  print(inner_func())
outer_func()
# inner_func() ->  이렇게 사용 못 함(outer함수 영역에서 벗어남)


def outer_func2(num):

  def inner_func2():
    print(num)
  
  return inner_func2

print("-"*20)
fn = outer_func2(50) # first-class function
fn() # Closure 호출

"""
first-class function
함수를 변수에 저장
함수 인수를 다른 함수 인수로 전달
함수에 리턴값을 함수로 함

Closure
내부 함수를 구현하고 내부 함수를 리턴
"""

def square(n):
  return n*n

fn = square

print("="*20)
print(fn(5))

# =======================

def html_creator(tag):

  def text_wrap(msg):
    print(f"<{tag}>{msg}</{tag}>")

  return text_wrap

h1_creator = html_creator('h1')
img_creator = html_creator('img')

h1_creator('h1태그는 제목 태그임')
img_creator('img태그는 이미지를 넣을 수 있음')

del html_creator

h1_creator('zzzz')
img_creator('이것도?') # 외부 함수가 삭제되도 사용 가능함

# 데코레이터 => 자바 어노테이션 
# @어쩌구~~

import datetime

def logger_login():
  print(datetime.datetime.now())
  print("login~~")
  print(datetime.datetime.now())

logger_login()

# 데코레이터를 생성
def datetime_deco(func):
  def wrapper():
    print(datetime.datetime.now())
    func()
    print(datetime.datetime.now())
  return wrapper

print("-"*20)
@datetime_deco
def login():
  print("로그인을 시도합니다")
login()