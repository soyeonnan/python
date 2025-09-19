import requests

headers = {
  'user-agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
}

# 헤더를 추가해도 거부가 될 수 있음
# 쿠키를 이용하게 됨
# 쿠키에는 다양한 정보들이 숨겨져 있음
# 로그인 한 사람인지... , 화폐는 뭘 사용하나... , 언제 접속한 사람인지 등등...

cookies = {
  'session-id':'130-4096060-9255707',
  'session-id-time' :'2082787201l',
  'i18n-prefs':'USD',
  'lc-main':'ko_KR',
  'sp-cdn':'L5Z9:KR',
  'ubid-main':'132-2328143-3282012',
  'session-token':'RsJnop/5gmlnMNSfoFF8NW9dtqLseijAHDu6uzFFSjREWH21JvlHmk0cny2RBNLlo6MxhaBkks6vRkC6AxRIZnXRlJvSnEzkIzuxEYvAHabbqzCCek6tN6LG3y4jDADXi+qVuAgBGEkPOsjPn6PsH/oqh+qHSLHipZtuqX03NtZ/P/A1SgxJ3iPK+FiexZl9NW7l222tL2wJP1i84h3sf/Cq3YVipskDLrGgQZbFGPKvIIyQeQpATzSjUuvqK4p+zY3AVT7PfbfHUm/EU8epD/MMmBt1zxdr02pBH8xlA90KtN9CsgEcuFVZLhBpt03L1leteOuW8Dt8R6pYQ6iKP75YcU0zgiBo',
  'csm-hit':'adb:adblk_no&t:1757658053389&tb:Y8GWZ9DFBWW0TDN0Q47Z+s-85FVJAHH1B8S3AED0GBV|1757658053389',
  'rxc':'AGgawoJldUFPnIx/j4M' ,# headers=headers,cookies=cookies -> 입력했었는데 알 수 없음(없어야지 실행 됨)
}

response = requests.get('https://www.amazon.com/s?i=aps&k=%EC%BB%B4%ED%93%A8%ED%84%B0&ref=nb_sb_noss&url=search-alias%3Daps',headers=headers)

# 아마존은 파이썬으로 접속이나 요청한 걸 파악해서 차단
# 헤더에 정보가 다 들어있음
print(response.content)
print(response.status_code)

