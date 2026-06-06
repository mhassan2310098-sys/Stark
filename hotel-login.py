import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

options = webdriver.EdgeOptions()
options.add_experimental_option("detach", True)

service_obj = Service()
driver = webdriver.Edge(options=options, service=service_obj)

driver.maximize_window()
driver.get("http://localhost:3000/hotel-login")

time.sleep(2)

driver.find_element(By.NAME, "email").send_keys("mhassan2310098@bscse.uiu.ac.bd")

time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys("123456")

time.sleep(2)

driver.find_element(By.CLASS_NAME, "submit-btn").click()