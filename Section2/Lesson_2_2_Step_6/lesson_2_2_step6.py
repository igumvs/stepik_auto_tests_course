from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

link = "https://SunInJuly.github.io/execute_script.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    y = calc(x)

    browser.execute_script("window.scrollBy(0, 100);")

    # time.sleep(1)
    input1 = browser.find_element(By.ID, "answer")
    input1.send_keys(y)
    time.sleep(1)

    checkbox_my = browser.find_element(By.CSS_SELECTOR, "[id='robotCheckbox']")
    checkbox_my.click()
    time.sleep(1)

    radiobutton_my = browser.find_element(By.CSS_SELECTOR, "[id='robotsRule']")
    radiobutton_my.click()
    # time.sleep(1)

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()
    # print(browser.switch_to.alert.text.split()[-1]) # посмотреть числовой ответ в всплывающем окне

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла