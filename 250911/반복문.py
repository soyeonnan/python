# while 문
"""
조건식이 True 일 때 반복
while 조건식:
  반복할 코드
"""

num = 1
sum = 0

while num <= 10:
  print(f"숫자 : {num}")
  sum += num
  num += 1
print(f"총 합계 : {sum}")

# 1~10까지 반복하다가 입력받은 수의 배수면 반복 종료
num = 1
i = int(input("숫자 입력 : "))

while num <= 10:
  print(f"숫자 : {num}")
  if num % i == 0 :
    break
  num += 1
else:
  print("zzzz")

# while 문에 else는 반복이 정상적으로 종료 될 경우
# 실행 할 코드를 넣을 수 있음
# break로 종료 시 작동 안 함

# while True :      <- 무한 반복 


# for 문
"""
for 반복용변수 in 반복할객체 :
  반복 실행 할 코드
"""
# 반복 할 객체에 리스트나 튜플 같은 것들이 들어감

list = ["aaa","bbb","ccc"]

# list에 있는 걸 하나씩 i에 넣어서 반복해라~
for i in list:
  print(i)

list = [ (1,2),(50,100),(99,5) ] # 리스트 안에 튜플들이 들어있음

for (a,b) in list :
  print(f"a : {a} b : {b}")
  print(f"a+b = {a+b}")

# range 한수
a = range(0,10) # 0~10까지의 객체를 만들어 주는 함수
# range( 시작, 끝, 증감 ) : 끝 번호 전까지 나옴 

# 1부터 10까지 반복
for i in range(1,11):  # 11전까지니까 10까지 반복이 돎
  print(i)

print("="*20)
for i in range(5): # 1개만 적으면 시작하는 걸 자동으로 0을 넣어줌
  print(i)

for i in range(1,10,2): # 1부터 10전까지(9) 2씩 증가하면서 반복
  print(i)

# 딕셔너리로 반복문을 돌릴 때에는 키로 돌릴지 벨류로 돌릴지
# 둘 다 돌릴지 결정해줘야 함
dict = {
  "name" : "홍길동",
  "age" : 20,
  "addr" : "서울",
  "gender" : "남"
}

for k in dict: # dict.keys() -> 이거랑 같다고 보면 됨
  print(k) # k는 key만 나옴

for v in dict.values():
  print(v) # value만 나옴

print(dict.items())

for k,v in dict.items() :
  print(f"{k}:{v}") # 키와 벨류 둘 다 나오게 가능


# a의 값에 2배를 result에 넣고 싶음
# 리스트 *2 를 하면 반복되서 8개의 리스트가 생성되므로
# 빈 리스트에 2배 한 값을 넣어주면 됨
a = [10,20,30,40]
result = []

for i in a:
  result.append( i*2 )
print(result) 

# 컴프리헨션
# for, if 한 줄로 축약해서 만들고 
# 새로운 리스트, 딕셔너리등을 만들어주는 문법
a = [10,20,30,40]
result = [ i * 2 for i in a ]
print(result)

# 식 for 반복변수 in 반복객체

# if도 넣을 수 있음
# 식 for 반복변수 in 반복객체 if 조건식

result = [ i * 2 for i in a if i % 20 == 0 ]
print(result) # 10,20,30,40중에 20으로 나눴을 때 나머지가 0이 되는 건 20,40밖에 없는데 그걸 *2 함

a = [i for i in range(1,11)]
print(a) # 1부터 10까지 반복해서 i에 넣는데 i만큼 돌림 (100나옴)

a = ["aaa","bb","cc"]

for data in a:
  print(data[0]) # 오 이렇게 하면 맨 앞에만 돌아감

for i, data in enumerate(a):
  print(f"반복인덱스 : {i}, 내용 : {data}")

name = ["aa","bb","cc"]
score = [100,80,90]
print("="*20)

for n,s in zip(name, score): # zip이라는 함수를 이용해서 두 개의 리스트르르 묶어 줄 수 있음
  print(f"{n}:{s}") # n[0] 은 문자열이라서 앞에가 뽑아지는데 s[0]은 int라서 그런지 앞에만 뽑아내는게 안 됨

