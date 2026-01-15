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

Email = wait.until(
    EC.element_to_be_clickable((By.ID, "nes-input"))
)
Email.click()
Email.send_keys("Perunggu")

# Klik Search Button

Search = wait.until(
    EC.element_to_be_clickable((By.ID, "nes-btn-search"))
)
Search.click()

# Alert Message
   
error_msg = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'Hasil Pencarian tidak ditemukan')]"))
)

assert error_msg.is_displayed()

input("Tekan ENTER untuk menutup browser...")
driver.quit()