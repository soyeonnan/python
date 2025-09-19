def add(a,b):
  return a+b
class A:
  def test(self):
    return "A hello"

# name일때만 실행하도록 조건문을 걸어둠
# 임폴트해서 다른 곳에서 불러서 사용할때는 안 뜸
# 이유는 __name__ 은 다른 곳에서 임폴트해서 보면 __main__으로 변경 됨
if __name__ == "__main__":
  print("테스트 하는 중...")
  print(__name__)
  print( add(20,30) )