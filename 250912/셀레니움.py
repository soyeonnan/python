from selenium import webdriver
import time
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome()
driver.get('https://www.naver.com')

# input("뭐 입력하면 종료됨")
# driver.quit()
# time.sleep(10)
