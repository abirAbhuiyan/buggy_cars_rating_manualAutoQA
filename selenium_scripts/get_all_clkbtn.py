from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
driver.get("https://buggy.justtestit.org")
print("Site loaded")


driver.find_element(By.NAME, "login").send_keys("testtt")
driver.find_element(By.NAME, "password").send_keys("Abcd1234#")
driver.find_element(By.XPATH, "//button[contains(text(), 'Login')]").click()
print("Logged in")
time.sleep(3)


elements = driver.find_elements(By.XPATH, "//a | //button")
for idx, element in enumerate(elements, start=1):
    try:
        print(f"{idx}. {element.tag_name} - {element.text.strip()} - {element.get_attribute('href')}")
    except Exception as e:
        print(f"{idx}. Error reading element: {e}")

driver.quit()
