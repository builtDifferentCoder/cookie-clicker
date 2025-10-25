import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

chrome_driver_path = r"C:\chromedriver-win64\chromedriver.exe"

service = Service(chrome_driver_path)

driver = webdriver.Chrome(service=service)
driver.get("https://orteil.dashnet.org/cookieclicker/")

cookie=driver.find_element(By.ID,value="cookie" )

items=driver.find_elements(By.CSS_SELECTOR,value="#store div")
item_ids=[item.get_attribute("id") for item in items]

timeout=time.time()*5
five_min=time.time()+60*5
while True:
    cookie.click()

    if time.time()>timeout:
        all_prices=driver.find_elements(By.CSS_SELECTOR,value="#store b")
        item_prices=[]

        for price in all_prices:
            element=price.text
            if element!="":
                cost=int(element.split("-")[1].strip().replace(",",""))
                item_prices.append(cost)

        cookie_upgrades={}
        for n in range(len(item_prices)):
            cookie_upgrades[item_prices[n]]=item_ids[n]


        money=driver.find_element(By.ID,value="money").text
        if "," in money:
            money=money.replace(",","")

        cookie_count=int(money)

        affordable_upgrades={}

        for cost,id in cookie_upgrades.items():
            if cookie_count>cost:
                affordable_upgrades[cost]=id

        highest_affordable=max(affordable_upgrades)

        to_purchase=affordable_upgrades[highest_affordable]

        driver.find_element(By.ID,value=to_purchase).click()

        timeout=time.time()+5

    if time.time()>five_min:
        cookie_per_s=driver.find_element(By.ID,value='cps').text
        print(cookie_per_s)
        break


