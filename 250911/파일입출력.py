# 파일 열기
# open(파일명,모드,인코딩)
# 작업 이후 close()하기
# 모드 : r - 읽기 모드, w - 쓰기 모드, a - 추가 모드
path = "C:/aaa/bbb/www/ttt.txt" # 파일경로
path = r"C:'\aaa\bbb\www\ttt.txt" # \를 사용하면 익스케이프(줄바꿈)으로 인식함 -> \\ 이렇게 두개 써도 되지만 귀찮으니까 앞에 r을 붙혀줌
f = open("test.txt","w", encoding='utf-8') # 경로를 따로 적어주면 지정도 가능함

print("adgdfg",file=f)
f.write("123456") # \n을 안하면 줄바꿈이 안 됨
f.write("ghfghfgh하") # 한글은 깨짐 encoding='utf-8' 인코딩을 적어주면 한글도 입력 가능

for i in range(5):
  f.write(f"{i}:반복문 넣기\n")

f.close()

f = open('test.txt','r',encoding='utf-8')

a = f.read() # 파일의 모든 내용을 읽어옴
print(a)

print("="*20)
# 줄 단위로 가져오기
while True:
  line = f.readline() # 한 줄 한 줄씩 불러옴(프린트에 줄바꿈이 기본이고 메모장에도 기본값이 줄바꿈이라 공백 줄이 생김
  print(line) # -> end=''변경해주면 기존이랑 같음)
  if not line:
    break

print( f.read() )
f.close()

# =====================================

f = open('test.txt','r',encoding='utf-8')
# readline은 실행 할 때마다 한 줄씩 리턴
# rearlines는 각 각 라인들을 list에 담아서 리턴
lines = f.readlines()
print(lines)
for line in lines:
  print(line, end='')

f.close()

f = open('test.txt','a',encoding='utf-8')

f.write("추가하기~~~")

f.close()


# with
with open('test.txt','a',encoding='utf-8') as f: # as는 DB처럼 별칭이라고 생각하면 됨
  f.write('with사용해보기~~\n')
  f.write('with사용해보기~~\n')


에스프레소 = []
아메리카노 = []
카페라떼 = []
카푸치노 = []

with open('커피.txt','r',encoding='utf-8') as f:
  header = f.readline()

  for line in f:
    data = line.split()
    에스프레소.append( int(data[1]) )
    아메리카노.append( int(data[2]) )
    카페라떼.append( int(data[3]) )
    카푸치노.append( int(data[4]) )
    
print("="*20)    
print( sum(에스프레소) )
print( sum(아메리카노) )
print( sum(카페라떼) ) 
print( sum(카푸치노) ) 

  # lines = f.readlines()
  # print(lines[1].split())

  # for line in lines:
  #   print(line, end='')
