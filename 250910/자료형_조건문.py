# if문
# 기본 형식
"""
파이썬은 {}로 영역 구분을 하지 않고 들여쓰기로 구분을 하므로 신경써서 작업

if 조건식1 : 
  조건식1 참일 때 실행 할 코드
elif 조건식2 : 
  조건식2 참일 때 실행 할 코드
else :
  모두 거짓 일 때 실행 할 코드
"""

# a가 5보다 크면 우수, 아니면 불합격
a = 10

if a>5:
  print('우수')
else :
  print('불합격')

kor = int(input("국어 점수 :"))
eng = int(input("영어 점수 :"))
math = int(input("수학 점수 :"))

if kor+eng+math >= 80 :
  print('상')
elif kor+eng+math >= 60 :
  print('중')
else :
  print('하')


# 평균 구하는 걸 안함 ㅋㅋㅋ

kor, eng, math = input("숫자 3개 입력 : ").split() # split()은 리스트 형태로 분리시켜주는 함수
# 대신 입력 할 때 띄어쓰기를 꼭 해줘야 함
avg = (int(kor), int(eng), int(math)) /3

if avg >= 80 :
  print('상')
elif avg >= 60 :
  print('중')
else :
  print('하')

# 삼항 연산자
# 조건식 and 참 일때 or 거짓 일 째
num = 7
result = (num %2 == 1) and "홀수" or "짝수"
print(result)
