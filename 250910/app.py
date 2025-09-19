print("hello python")
print(11111111)
print([1,2,3])
print(1+20)
print("r가나다","abc","1234")
print("aaaa \n bbb")
print('qqqqqqq')
print("""sfasfsdfgdgsdgfdgfdgdfg
      aaaaaaaaaaaaaaaaaaa
      bbbbbbbbbbbbb""")

# end는 끝나는 속성을 지정가능
print("="*10) 
print("줄바꿈이 가능한 이유", end="\n")
print("end속성값을 변경", end="")
print(" end속성을 빈 문자열로 처리함 ")
print("end를 줄바꿈 말고 다른걸로", end="-")
print(end="\n")

# sep은 ,하고 " "이 속성을 기본값으로 가지고 있어서 다른걸로 지정 가능
print("="*10) 
print("hello", "python", "world") 
print("hello", "python", "world", sep="\n") 

# end랑 sep 설정을 동시에도 가능함 

# print함수는 출력해주는 함수
# js처럼 ,로 고분해서 여러개를 출력할 수 있고
# sep속성으로 구분 기호를 직접 지정도 가능함
# end 속성으로 print가 종료된 후 처리 할 값도 직접 지정 가능
"""
여러 줄 주석은 따옴표 3개로 처리함
111
222
"""

a = 10 # 변수
name = "홍길동"
age = 30
gender = "여"
score = 3.14
print(a,name,age,gender,score)
#  이름 : 홍길동
print("이름 : " + name)
# print("나이 : " + age) -> 문자와 숫자 더하기가 오류 (ㅍ이썬에서 타입 구분을 하긴 함)

# 옛날 방법(책도 이렇게 씀)
print("===옛날 방식 ===")
print("이름 : {}".format(name))
print("나이 : {}, 성별 : {}".format(age,gender))

# 요즘 방식 (3.7인가에 생김)
print("===요즘 방식 ===")
print(f"이름 : {name}")
print(f"이름 : {name}, 나이 : {age}, 성별 : {gender}")

print("===정렬도 가능함===")
print(f"|{10:5}|") # 5칸 내에서 10을 표시하라는 것임(?,?,?,1,0 -> 이렇게 정렬되서 나옴) + 오른쪽 정렬
print(f"|{10:<6}|") # 6칸 내에서 왼쪽 정렬
print(f"|{10:^6}|") # 6칸 내에서 가운데 정렬
print(f"{3.1564654:.2f}") # 소수 2째 자리까지 

# 입력문
name = input("이름 입력 : ") # input 함수가 입력받은 값을 리턴
print(f"입력 값 : {name}")

"""
숫자 두 개를 입력 받아서 두 수의 합을 출력
"""

# input 함수로 리턴 된 결과는 무조건 문자열
# 숫자형 데이터들은 반드시 형변환 처리를 해야 함
num1 = int(input("숫자 1 입력 : "))
num2 = int(input("숫자 2 입력 : "))
print(f"두 수의 합 : {num1+num2}")