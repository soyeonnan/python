result = {
  'A+' : 4.5,
  'A' : 4.0,
  'B+' : 3.5,
  'B' : 3.0,
  'C+' : 2.5,
  'C' : 2.0,
  'D+' : 1.5,
  'D' : 1.0,
  'F' : 0
}
grade = input("등급 : 입력 ")

if grade in result:
  print(f"등급 : {grade}, 평점 : {result[grade]}")
else : 
  print("잘못 입력")




