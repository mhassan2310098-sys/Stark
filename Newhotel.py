import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

options = webdriver.EdgeOptions()
options.add_experimental_option("detach", True)

service_obj = Service()
driver = webdriver.Edge(options=options, service=service_obj)

driver.maximize_window()

# Step 1: Login first to get access to dashboard
driver.get("http://localhost:3000/hotel-login")
time.sleep(2)

driver.find_element(By.NAME, "email").send_keys("mhassan2310098@bscse.uiu.ac.bd")
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys("123456")
time.sleep(2)

driver.find_element(By.CLASS_NAME, "submit-btn").click()
time.sleep(3)

# Step 2: Click "Add New Hotel" tab button
driver.find_element(By.XPATH, "//button[contains(text(), 'Add New Hotel')]").click()
time.sleep(2)

# Step 3: Fill in Hotel Name
driver.find_elements(By.CLASS_NAME, "form-input")[0].send_keys("Grand Ocean Resort")
time.sleep(2)

# Step 4: Fill in Location
driver.find_elements(By.CLASS_NAME, "form-input")[1].send_keys("Marine Drive, Kolatoli")
time.sleep(2)

# Step 5: Fill in City
driver.find_elements(By.CLASS_NAME, "form-input")[2].send_keys("cox's bazar")
time.sleep(2)

# Step 6: Fill in Image URL
driver.find_elements(By.CLASS_NAME, "form-input")[3].send_keys("https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=800")
time.sleep(2)

# Step 7: Fill in Description (textarea)
driver.find_element(By.TAG_NAME, "textarea").send_keys("A beautiful beachfront resort with stunning ocean views and world-class amenities.")
time.sleep(2)

# Step 8: Fill in Min Price
driver.find_elements(By.CSS_SELECTOR, "input[type='number']")[0].send_keys("3000")
time.sleep(2)

# Step 9: Fill in Max Price
driver.find_elements(By.CSS_SELECTOR, "input[type='number']")[1].send_keys("15000")
time.sleep(2)

# Step 10: Select Tier from dropdown
tier_select = driver.find_element(By.TAG_NAME, "select")
tier_select.find_element(By.XPATH, "//option[@value='Luxury']").click()
time.sleep(2)

# Step 11: Pick some amenities (Pool, WiFi, Gym)
amenity_buttons = driver.find_elements(By.XPATH, "//button[@type='button']")
target_amenities = ["Pool", "WiFi", "Gym", "Restaurant"]
for btn in amenity_buttons:
    if btn.text in target_amenities:
        btn.click()
        time.sleep(1)

time.sleep(2)

# Step 12: Submit the form
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(3)