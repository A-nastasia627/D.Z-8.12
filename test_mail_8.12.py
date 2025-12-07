import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from selenium.webdriver import Keys
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


s = Service(r'./chromedriver.exe')
driver = webdriver.Chrome (service=s)
driver.maximize_window()

driver.get("https://ya.ru")
time.sleep(5)

search_field = driver.find_element(By.ID,  "text")
if not search_field:
    print("Поле ввода отсутствует")
else:
    print("Поле ввода найдено")

search_field.send_keys("mail")
# search_field.send_keys(Keys.ENTER)
search_field.submit()
time.sleep(5)

driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
time.sleep(3)
mail_link = driver.find_element(By.XPATH, '//*[@id="search-result"]//li//a[contains(normalize-space(),"Mail: Почта, Облако, Календарь, Заметки, Покупки")]')
mail_link.click()
time.sleep(3)

handles = driver.window_handles
driver.switch_to.window(handles[1])
time.sleep(3)

login_button = '//button[contains(text(), "Войти")]'
login_button_t = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, login_button)))

if login_button_t:
    print("Кнопка 'Войти' найдена")
    login_button_t.click()
    time.sleep(2)
else:
    print("Кнопка не найдена")

iframe = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//iframe[contains(@class, "ag-popup__frame__layout__iframe")]')))
driver.switch_to.frame(iframe)

login_write = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "email")))
login_write.click()
login_write.send_keys("test")
time.sleep(3)
driver.quit()








# driver.switch_to.window(new_window)
# iframe = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//iframe'.....)))
#оконо- класс-  ag-popup__frame__layout__iframe