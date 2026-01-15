from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.loket.com/")

wait = WebDriverWait(driver, 10)

# Terima Cookies

driver.find_element(By.CLASS_NAME, "cky-btn-accept").click()

# Klik Search dan Input

Search = wait.until(
    EC.element_to_be_clickable((By.ID, "nes-input"))
)
Search.click()
Search.send_keys("Musikal Perahu Kertas")

# Klik Search Button

Search = wait.until(
    EC.element_to_be_clickable((By.ID, "nes-btn-search"))
)
Search.click()

# Hasil Pencarian
   
result_msg = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'Musikal Perahu Kertas')]"))
)

assert result_msg.is_displayed()

input("Tekan ENTER untuk menutup browser...")
driver.quit()