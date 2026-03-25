from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

MyDriver = webdriver.Chrome()
MyDriver.get("https://www.trendyol.com/")

wait = WebDriverWait(MyDriver,10)

try:
    RejectButton = wait.until(EC.element_to_be_clickable((By.ID,"onetrust-reject-all-handler")))
    RejectButton.click()
except:
    print("there is no pop up")


try:
    GenderSelection = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//div[text()='Erkek']"))
)
    GenderSelection.click()
except:
    print("button not found")

try:
    YemekButonu = MyDriver.find_element(By.XPATH, "//li[@class='react-multi-carousel-item react-multi-carousel-item--active carousel-item-visible' and @data-index='1']")
    YemekButonu.click()
except:
    print("element not found")

assert "https://tgoyemek.com/restoranlar?ref=trendyo" in MyDriver.current_url


    


input("enter to continiue")

MyDriver.quit()