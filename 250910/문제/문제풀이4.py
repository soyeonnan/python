now = int(input("현재 층 입력 : "))
move = int(input("이동 할 층 입력 : "))
where = input("up? down?")

if (now < move and where == "up") or (now > move and where == "down"):
  print("이동 가능")
else :
  print("이동 불가능")



