from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
from selenium.webdriver.support.ui import Select


#link = "https://suninjuly.github.io/selects1.html"
link = "https://suninjuly.github.io/selects2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    number1 = browser.find_element(By.CSS_SELECTOR, "[id='num1']")
    number2 = browser.find_element(By.CSS_SELECTOR, "[id='num2']")

    y = int(number1.text) + int(number2.text)
    y_str = str(y)
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value(y_str)

    time.sleep(2)

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(7)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла