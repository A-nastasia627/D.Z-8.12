# https://demoqa.com/text-box. Написать автотест для заполнения полей и отправки формы
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from selenium.webdriver import Keys
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = 'https://demoqa.com/text-box'

s = Service(r'./chromedriver.exe')
driver = webdriver.Chrome (service=s)
driver.maximize_window()
driver.get(BASE_URL)

user_form = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, 'userForm')))

name_input = driver.find_element(By.ID, 'userName')
name_input.send_keys('Livan')

email_input = driver.find_element(By.ID, 'userEmail')
email_input.send_keys('Livan@mail.com')

c_address_input = driver.find_element(By.ID, 'currentAddress')
c_address_input.send_keys('Mexico, New_street 9')

p_address_input = driver.find_element(By.ID, 'permanentAddress')
p_address_input.send_keys('Mexico, Gold_street 55')
time.sleep(5)

button = driver.find_element(By.ID, 'submit')
# driver.execute_script("arguments[0].scrollIntoView(true);", button)
driver.execute_script("arguments[0].scrollIntoView(true);", p_address_input)
time.sleep(3)

button.click()
time.sleep(3)
driver.quit()