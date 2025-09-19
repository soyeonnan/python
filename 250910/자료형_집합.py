"""
집합 자료형 ( set )
중복 허용 안 함, 순서가 없음(그래서 뽑아낼 수가 없고 뽑아내려면 리스트 형태로 형변환 작업을 거쳐야 함)
"""

a = set( [1, 2, 3] )
print(a)
print(type(a))

a = set( [1, 2, 3, 3, 3, 3, 3, 3] ) # 중복 불가능이라서 중복되는 값은 한 개만 들어감
print(a)
print(type(a))

a = {1, 2, 3} # 중괄호도 가능함 {}
print(a)
print(type(a))

a = {} # 빈 set을 만들고 싶지만 dict(딕셔너리)로 만들어짐
print(a)
print(type(a)) 

a = set() # 빈 set 생성
print(a)
print(type(a)) 

# 리스트를 이용해서 set 생성
a = set("hello python world") # 중복은 없게 한 글자씩 리스트 형태로 만들어 줌
print(a)
print(type(a)) 

# print(a[0]) -> 순서가 없어서 인덱스를 봅아 낼 수가 없음
list = list(a) # 형변환 작업
print(list)

a = set([10,20,30,40,50])
print(a)
print(type(a)) 

# 추가하기
a.add(550)
print(a)

a.update({100,200,700})
print(a)

a.update([11,220],{770})
print(a)

# 삭제하기
a.remove(100)
print(a)
# a.remove(99999) -> 없는 걸 지우라고 하면 에러남
a.discard(550) # 이것도 잘 지워짐
print(a)

print( a.discard(9999) ) # 에러는 안 나오고 None이 나옴