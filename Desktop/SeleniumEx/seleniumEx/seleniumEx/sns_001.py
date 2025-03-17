import time
import pyperclip

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By



s = Service()
options = Options()
options.add_experimental_option("detach", True)
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_argument("start-maximized")

handle_file = open('loginInfo', 'r')

contents = handle_file.readlines()

txt_len = contents.len()

driver = webdriver.Chrome(service = s, options=options)

driver.get('https://www.instagram.com')

for i in range(0, txt_len):
    contents = handle_file.readline()
    driver.get(contents)

time.sleep(2)

# 게시물 작성 클릭
insta_box = driver.find_element(By.XPATH, '//*[@id="mount_0_0_Ns"]/div/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div/div/div/div/div[2]/div[7]/div/span/div/a/div')
insta_box.click()

# 트윗 버튼 클릭
tweet_button = driver.find_element(By.XPATH, '//div[@data-testid="tweetButtonInline"]')
tweet_button.click()

driver.close()