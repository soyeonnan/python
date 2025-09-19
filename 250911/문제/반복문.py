sum = 0
for i in range(1,101):
  if i % 3 == 0 and i % 5 == 0:
    sum += i
if sum % 2 == 0:
  print("짝수")
else:
  print("홀수")

num = int(input("홀수 입력 : "))

for i in range(1,num+1,2): # 별 개수가 증가되는 반복문
  sp = (num - i) // 2 # 스페이스바 찍어 낼 개수
  print( " " * sp + "*" * i )

for i in range(num-2,0,-2): # 별 개수가 증가되는 반복문
  sp = (num - i) // 2 # 스페이스바 찍어 낼 개수
  print( " " * sp + "*" * i )

  

