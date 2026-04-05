from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select
import time

# Launch browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 1️⃣ Open Website & Validate Title
driver.get("https://the-internet.herokuapp.com")
time.sleep(2)

assert "The Internet" in driver.title
print("✅ Title Verified")

# 2️⃣ Click Checkboxes Page
driver.find_element(By.LINK_TEXT, "Checkboxes").click()
time.sleep(2)

# 3️⃣ Select Checkbox
checkbox = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]")
checkbox.click()
print("✅ Checkbox Clicked")

# Go back to home
driver.back()
time.sleep(2)

# 4️⃣ Dropdown Selection
driver.find_element(By.LINK_TEXT, "Dropdown").click()
time.sleep(2)

dropdown = Select(driver.find_element(By.ID, "dropdown"))
dropdown.select_by_visible_text("Option 1")
print("✅ Dropdown Selected")

# Go back
driver.back()
time.sleep(2)

# 5️⃣ Login Test
driver.find_element(By.LINK_TEXT, "Form Authentication").click()
time.sleep(2)

driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)

message = driver.find_element(By.ID, "flash").text
assert "You logged into a secure area!" in message
print("✅ Login Successful")

# Close browser
input("Press Enter to close...")
driver.quit()