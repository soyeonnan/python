from selenium import webdriver
import time
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
chrome_options = Options()
chrome_options.add_experimental_option("detach",True)
from selenium.webdriver.common.keys import Keys

아이디 = ""
비밀번호 = ""

driver = webdriver.Chrome()
driver.get('https://www.instagram.com/')
time.sleep(1) # 1초 정도 기다려

# input("뭐 입력하면 종료됨")
# driver.quit()

# id_input.click()
id_input = driver.find_element(By.CSS_SELECTOR, '#loginForm > div.html-div.x14z9mp.xat24cr.x1lziwak.xexx8yu.xyri2b.x18d9i69.x1c1uobl.x9f619.xjbqb8w.x78zum5.x15mokao.x1ga7v0g.x16uus16.xbiv7yw.xqui205.x1n2onr6.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > div:nth-child(1) > div > label > input')
pass_input = driver.find_element(By.CSS_SELECTOR, '#loginForm > div.html-div.x14z9mp.xat24cr.x1lziwak.xexx8yu.xyri2b.x18d9i69.x1c1uobl.x9f619.xjbqb8w.x78zum5.x15mokao.x1ga7v0g.x16uus16.xbiv7yw.xqui205.x1n2onr6.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > div:nth-child(2) > div > label > input')
id_input.send_keys(아이디)
pass_input.send_keys(비밀번호)

pass_input.send_keys(Keys.ENTER)

time.sleep(5)
driver.get('https://www.instagram.com/p/DOU8BhZEtBB/')

# 페이지가 로딩 될 대까지 10초 대기해라
#  그 전에 로딩되면 기다리지 말고 다음으로 넘어감
driver.implicitly_wait(10)
post = driver.find_element(By.CSS_SELECTOR, '._aagw')
post.click()

input('뭐 입력하면 종료')