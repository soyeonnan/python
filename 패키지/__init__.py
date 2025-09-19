# from . import module1,mocule2
#  .은 자기 자신
# 패키지 폴더 내부에 init이 있어야 파이썬이 이것을 패키지로 인식을 함
# 요즘에는 업그레이드가 되서 안 넣어도 인식이 되긴 함
# 지금도 쓰는 이유 중 하나는 편의성이 좋음

from .module1 import add, A
from .mocule2 import mul, B