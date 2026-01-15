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


# Klik Masuk

wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Masuk')]"))
).click()

# Input Email

Email = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "c-input"))
)
Email.click()
Email.send_keys("kajolhtj.com")

# Login Button

Masuk = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "form button.c-button-primary")
    )
)
Masuk.click()
 
# Alert Message
   
error_msg = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'Email tidak valid')]"))
)

assert error_msg.is_displayed()

input("Tekan ENTER untuk menutup browser...")
driver.quit()
