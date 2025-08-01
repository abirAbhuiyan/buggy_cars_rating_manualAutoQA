from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup
driver = webdriver.Chrome()
driver.get("https://buggy.justtestit.org")
print("Site loaded")

try:
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "login")))

    driver.find_element(By.NAME, "login").send_keys("testtt")
    driver.find_element(By.NAME, "password").send_keys("Abcd1234#")


    driver.find_element(By.CLASS_NAME, "btn-success").click()

    time.sleep(3)


    if "Popular Make" in driver.page_source:
        print("Login successful")
    else:
        print("Login failed")

except Exception as e:
    print("Error occurred:", e)

finally:
    driver.quit()
