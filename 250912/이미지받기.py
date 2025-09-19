from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import urllib.request

driver = webdriver.Chrome()
driver.get('https://www.google.com/search?q=%EA%B3%BC%EC%9D%BC&sca_esv=53569ca3ec5332b8&hl=ko&udm=2&biw=1135&bih=953&ei=4N7DaPzwGurS2roPifvo2A0&ved=0ahUKEwj84ND869KPAxVqqVYBHYk9GtsQ4dUDCBE&uact=5&oq=%EA%B3%BC%EC%9D%BC&gs_lp=EgNpbWciBuqzvOydvDIIEAAYgAQYsQMyBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgYQABgHGB5IjAJQAFgAcAF4AJABAJgBAKABAKoBALgBA8gBAJgCAaACCJgDAIgGAZIHATGgBwCyBwC4BwDCBwMyLTHIBwc&sclient=img')

time.sleep(3)
img_tags = driver.find_elements(By.CSS_SELECTOR,'#rso > div > div > div.wH6SXe.u32vCb > div > div .H8Rx8c img.YQ4gaf')

img_tags = img_tags[:30]

for i, tag in enumerate(img_tags):
  try:
    img_src = tag.get_attribute('src')
    urllib.request.urlretrieve(img_src, f'{i}.jpg')
  except:
    pass

input()

