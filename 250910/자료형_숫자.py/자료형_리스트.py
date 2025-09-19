"""
파이썬에는 배열이 없음
그와 유사한 리스트 자료형이 있음
리스트는 저장되는 데이터들의 자료형이 일치 할 필요는 없음
즉 숫자, 문자 등 다 때려 넣을 수 있음
"""

a = [1,2,3,4]
a = ['aa','bb','cc']
a = [1,'aa',3.14, True] # 자료형이 전부 일치하지 않아도 가능
a = [1, 2, ['aa','bb']] # 리스트안에 리스트도 쌉가능

a = [] # 빈 리스트 생성
a = list() # 빈 리스트 생성

a = [1,2,3]
print( a )
print( a[0],a[1],a[2], a[-1] )
print( a[:2] ) 

a = [1, 2, ["aaa","bbb","ccc"]]
print( a[0],a[2],a[2][1] )
print( a[2][1] )

a = [1,2,3]
b = [10,11,12]
print( a + b ) # 더하기가 가능
# print( int(a + b) ) -> 형 변환이 안 됨

print( a * 3 ) # 3번을 반복 함 (문자열 느낌)
print( len(a) ) 

a = [1,2,3]
# 1번방의 값을 10으로 수정
a[1] = 10
print( a[1] ) # 값을 변경하는게 가능 (리스트라서)

#  1번 삭제
del a[1]
print( a )

# del a
# print(a) # 없다고 뜸

a = [10,20,30,40,50]
a.pop(1) # 인덱스 번호를 넣으면 삭제해줌
print(a)
print( a.pop() )  # pop은 설정을 안 해주면 마지막에 있는 데이터를 리턴하고 삭제
print( a )

a.append("aa") # 추가 하는 거 (마지막에)
print(a)

a.insert(2, 'bb') # 지정한 인덱스에 추가
print( a )

a.remove('bb')
print(a) # 값을 찾아서 삭제

a = [10, 5, 20, 3, 7]
a.sort() # 크기가 작은 순서대로 정렬
print(a) 

a = [10, 5, 20, 3, 7]
a.reverse() # 정렬 아님 그냥 데이터들의 순서를 뒤집어 주는 거
print(a)

a.sort(reverse=True) # 내림차순은 reverse 속성값을 설정해주면 됨
print(a)

print( sum(a) ) # 더하기
print( max(a) ) # 최대 값 구하기
print( min(a) ) # 최소 값 구하기