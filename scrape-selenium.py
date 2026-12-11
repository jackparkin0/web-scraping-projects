from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://example.com")
for el in driver.find_elements(By.CSS_SELECTOR, ".item"):
    print(el.text)
driver.quit()
