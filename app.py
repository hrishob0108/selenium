from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import requests
import os

ops=Options()
ops.add_argument("--headless")
driver=webdriver.Chrome(options=ops)

driver.get("https://www.ril.com/investors/financial-reporting/online-annual-report",)
time.sleep(3)

pdfs=driver.find_elements(By.TAG_NAME,"a")

def fila(pdf):
    link=pdf.get_attribute("href")
    return link.endswith(".pdf")

j=1
pdfs=filter(fila,pdfs)
if not os.path.exists("/pdfs"):
    os.mkdir("pdfs")
    print("made pdfs floder")
for pdf in pdfs:
    href=pdf.get_attribute("href")
    text=pdf.text
    req=requests.get(href)
    print(href)
    with open(f"./pdfs/{text}.pdf","wb") as file:
        file.write(req.content)
    print(j)
    j+=1
print(pdfs)