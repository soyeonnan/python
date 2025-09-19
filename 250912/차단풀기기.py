import requests

headers = {
  'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
}

# 헤더를 추가해도 거부가 될 수 있음
# 쿠키를 이용하게 됨
# 쿠키에는 다양한 정보들이 숨겨져 있음
# 로그인한 사람인지..., 화폐는 뭘 사용하나..., 언제 접속한사람인지
# 등등...

cookies = {
  'session-id' : '133-6461885-8941648',
  'session-id-time':'2082787201l',
  'i18n-prefs':'USD',
  'lc-main':'en_US',
  'sp-cdn':"L5Z9:KR",
  'skin':'noskin',
  'ubid-main':'134-0630709-2892635',
  'session-token':'MKnB7sA0p+Ke0lLl71WciEYZ0wwUtvVcXrKkshVdZxgZX4V6PcTUsSb3mQCEv7mon1dYGyJFuQy+qqPcvj6CTsTcv346YwIeAnFTxWDBYIl+CRG410J/Q9WX4M98Rb2cVAy52WW9jUZsDZz56Vd1Lf0Fxq6ROWOGHEWHBPXtK9Bblc7p5X/N/NTlmYG7TtilrnzsndmcHtkX3neATGL4F4s4OZM4lpPL88OptTRWZZlvEGycscqyVG0JNWArwlcXQ7cY6xZMIADL8N7VyLO+jcsUwTA4OWWeikgccswp/Quhl0+O4cQlnq6HbiP91dbsuZQUA0/DvXjF3M5V5J6mWJfpBe3pNCgn',
}

response = requests.get('https://www.amazon.com/s?k=%EC%BB%B4%ED%93%A8%ED%84%B0&crid=JF5DSZCKSHPR&sprefix=%EC%BB%B4%ED%93%A8%2Caps%2C365&ref=nb_sb_noss_2', headers=headers, cookies=cookies)

# 아마존은 파이썬으로 접속이나 요청한걸 파악해서 차단
# 헤더에 정보가 다 들어있음
print(response.content)
print(response.status_code)
