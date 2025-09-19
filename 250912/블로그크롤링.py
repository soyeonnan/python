import requests
from bs4 import BeautifulSoup

def blog_croaling(page,keyword):
  response = requests.get(f'https://search.naver.com/search.naver?sm=tab_hty.top&ssc=tab.blog.all&query={keyword}&start={page}')
  soup = BeautifulSoup(response.content,'html.parser')

  print( soup.select('.title_link')[0].text )
  print( soup.select('.title_link')[1].text )
  print( soup.select('.title_link')[2].text )

  for i in range(30):
    print(f"{page + i}번째 블로그 제목 : {soup.select('.title_link')[i].text}")

blog_croaling(1,'컴퓨터')