# hour_1, min_1 = int(input("첫 번째 시간과 분을 입력 :"))
# hour_2, min_2 = int(input("두 번째 시간과 분을 입력 :"))

# if hour_1 >= hour_2 or min_1 >= min_2:
#   print(f"빠른 시간 : {hour_1} : {min_1}")
# elif hour_1 <= hour_2 or min_1 <= min_2:
#   print(f"늦은 시간 : {hour_1} : {min_1}")
# 여기까지가 작업 하던 것

"""
if h1 < h2 : 
  # 첫 번쨰가 빠른 거임
elif h1 > h2 :
  # 두 번쨰가 빠른 거임
else :
  if m1 < m2 :
  # 첫 번째가 빠름
  else :
  # 두 번째가 빠름
"""

# 답
h1 = int(input("첫 번째 시간 : "))
m1 = int(input("첫 번째 분 : "))
h2 = int(input("두 번째 시간 : "))
m2 = int(input("두 번째 분 : "))


t1 = h1 * 60 + m1
t2 = h2 * 60 + m2

if t1 < t2 :
  print(f"빠른 시간 : {h1}:{m1}")
  print(f"늦은 시간 : {h2}:{m2}")

else :
  print(f"빠른 시간 : {h2}:{m2}")
  print(f"늦은 시간 : {h1}:{m1}")

