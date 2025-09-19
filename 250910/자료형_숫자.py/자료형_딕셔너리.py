# 자바의 map, 자바스트립트의 object
# key-value로 구성되어 있음

a = {
  1 : 'zzz',
  2 : 'bbb'
}

print( a )
print( a[1] )

a['name'] = '홍길동' # a에 키와 벨류를 추가 가능
print( a )

a['name'] = '고길동' # 중복되는 키에 추가는 못 함 -> 교체 됨
print( a )

print(a.keys()) # 키들의 목록들을 가져오는 함수
print(a.values()) # 벨류들의 목록들을 가져오는 것도 가능

print(a.get('name')) # get을 사용해서 키의 값만 가져 올 수 있음 (key지정->해당 key의 value값을 알 수 있음)
print(a.get('dkfjghkjnjer')) # 존재하지 않는 key를 검색 -> None

# print(a['sdjfhskdjgnkjdfgnj']) -> 오류남 (없는 값)

print(a.get('sdfgfg',"없음")) # 없어서 없음이 뜨고
print(a.get('name',"없음")) # 있어서 있는 값(value)이 나옴

a = {
  'name' : '홍길동',
  'age' : 20,
  'gender' : '남'
}
print("="*20)
name, age, gender = a # 키만 들어가짐
print(name,age,gender)

print("="*20)
name, age, gender = a.values() # value를 가져옴
print(name,age,gender)

print('name' in a) # name이라는 key에 a가 있냐 (기본적으로 key)
print('고길동' in a.values() ) # .value를 해야 값으로 확인 가능

print( a.pop('age') ) # 해당하는 key 지우기 
print(a)

# 그럼 키를 추가하는 것은?

# 딕셔너리 반복하기
for key in a:
  print(key) # 파이썬은 {}로 구분하는 게 아니고 들여쓰기로 구분하기 떄문에 들여쓰기가 안 되어 있으면 오류남