# 파이썬에서 문자열은 따옴표 구분 안함
# 여러 줄 작업 따옴표 3개를 묶어서 처리

a = "python"
a = 'python'
a = """python"""
a = '''python'''

# 안녕하세요 "파이썬" 입니다.
print('안녕하세요 "파이썬" 입니다.')
print("안녕하세요 \"파이썬\" 입니다.")

a = "python"
# 글자 수
print( len(a) )

# 문자열 인덱싱, 슬라이싱
a = "hello python world"
print( a[0] ) # 인덱싱
print( a[-1] ) # 뒤에서부터 시작하는데 앞은 0부터 시작, 뒤는 -1부터 시작

# 슬라이싱
print( a[6:12] ) # 시작 번호부터 끝 번호 '전'까지
print( a[:5] ) # 처음부터하면 생략이 가능
print( a[13:] ) # 위와 마찬가지로 끝도 생략 가능
print( a[-5:] ) 

print("="*20)
b = a[-5:]
print(b) # world가 출력 (대입 연산자 가능)

# b[1] = "O"
# print(b[1]) -> 뽑아내는 건 가능하지만 이걸로 봐꾸려고 하는 건 불가능

print("="*20)
a = "hello python world"
print( a.count('o') ) # o가 몇 개임?

print( a.find('o') ) # o가 어디있음? (여러개 있으면 항상 첫 번째만 뽑아냄)
print( a.find('x') ) # 없는 걸 찾으라고 시킴 (없으면 -1 리턴)

print( a.index('o') ) # find와 동일함
# print( a.index('x') ) -> 없으면 에러남     

# find와 index의 차이는??

print( a.upper() ) # 전부 대문자로 변경
print( a ) # upper를 사용했어도 대입을 안 했기 때문에 여전히 소문자임

a = a.upper() # 이렇게 대입을 시켜놓으면 a는 값이 봐뀜
print( a ) 

print( a.lower() ) # 소문자로 변경

a = "hello python world"
print( a.replace("python", "java") ) # 문자열 치환? 시켜주는 거 (변경)

print("="*20)
str = "             zzz            "
print(f"|{str}|")
print(f"|{str.strip()}|" ) # 양쪽에 공백 제거

print( a.split() ) # 기본값이 공백을 기준으로 분리해줌

a = "20:30:35"
print( a.split() ) # 이렇게 하면 구분이 안 되고
print( a.split(":") ) # 구분 기호를 지정해주면 기본(공백)값이 아니더라도 지정 된 걸로 분리가능

# 구조 분해 할당
hour, min, sec = a.split(":")
print(f"시 : {hour} 분 : {min} 초 : {sec}") # 대신 갯수가 맞아야지 순차적으로 분리되서 대입이 가능

h, _, s = a.split(":") # _이거는 변수명인데 안 쓸거를 일단 갯수를 채워 넣기 위해 언더라인으로 표시(건너뛸게~라는 의미로 쓰임)
print(h,s)