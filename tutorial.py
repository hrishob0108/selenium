from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests

driver=webdriver.Chrome()
driver.get("https://www.wikipedia.org/")
#time.sleep(3)
search=driver.find_element(By.NAME,"search")
search.send_keys("Issac Newton")
search.submit()
time.sleep(10)
input("Press Enter to close the browser...")

driver.quit()

body=driver.find_elements(By.TAG_NAME,"img")
j=0
for i in body:
   src=i.get_attribute("src")
   req=requests.get(src)
   with open(f"image{j}.png","wb") as file:
       file.write(req.content)
       j+=1
print(body)