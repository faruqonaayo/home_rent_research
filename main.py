import time

from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

GOOGLE_FORM_URL = "https://forms.gle/TmQrbMg43moWn7tV8"
RENTAL_LIST_URL = "https://appbrewery.github.io/Zillow-Clone/"

response = requests.get(RENTAL_LIST_URL)
soup = BeautifulSoup(response.content, "html.parser")

# getting all listings from the website
all_listings = soup.select(selector=".List-c11n-8-84-3-photo-cards .ListItem-c11n-8-84-3-StyledListCardWrapper")

link_list = []
rent_list = []
address_list = []

for listing in all_listings:
    address_link_tag = listing.find(name="a")
    address = address_link_tag.text.strip()
    address_list.append(address)

    link = address_link_tag.get("href")
    link_list.append(link)

    property_card_price_tag = listing.find(name="span",)
    property_card_price = (property_card_price_tag.text.strip().replace("+","").replace("/mo", "")
                           .replace("1 bd", "").replace("1bd", "").strip())
    rent_list.append(property_card_price)

# using selenium to automate the data entry task
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get(GOOGLE_FORM_URL)

def submit_form(addr, rent, url):
    time.sleep(3)
    address_input = driver.find_element(By.XPATH,
                                        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    address_input.clear()
    address_input.send_keys(addr)

    link_input = driver.find_element(By.XPATH,
                                     '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link_input.clear()
    link_input.send_keys(url)

    price_input = driver.find_element(By.XPATH,
                                      '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price_input.clear()
    price_input.send_keys(rent)

    submit_btn = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    submit_btn.click()


for i in range(0, len(link_list)):
    submit_form(addr=address_list[i], rent=rent_list[i], url=link_list[i])
    print(f"Submitted record {i+1} of {len(link_list)}")
    time.sleep(3)
    submit_another = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[4]/a')
    submit_another.click()

driver.quit()