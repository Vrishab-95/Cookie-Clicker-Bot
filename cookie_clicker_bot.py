from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import time


def buy():

    shop_items = driver.find_elements(By.CSS_SELECTOR, ".unlocked.enabled")
    products = {item.get_attribute('id'):int(item.text.split("\n")[1]) for item in shop_items}

    product_prices=[value for key,value in products.items()]

    expensive_item = max(product_prices, default=0)
    if expensive_item == 0:
        return
    elif get_cookie_count() >= expensive_item:
        key = next((k for k, v in products.items() if v == expensive_item), None)

        # expensive_item_index = products.index(expensive_item)
        # buy_item = driver.find_element(By.ID, f"product{expensive_item_index}")

        buy_item=driver.find_element(By.ID,value=key)
        buy_item.click()
        # print(f"Bought product{expensive_item_index}")

def final_score():
    try:
        cookies_element = driver.find_element(by=By.ID, value="cookies")
        print(f"Final result: {cookies_element.text}")
    except NoSuchElementException:
        print("Couldn't get final cookie count")
    # print("Final Score:")
    # print("Total Cookies: ",get_cookie_count())
    # print(f"Cookies per second: {data.split(' ')[2]}")

def get_cookie_count():
    cookie_count = driver.find_element(By.ID, "cookies")
    cookie_data = str(cookie_count.text)
    return int(cookie_data.split("\n")[0].split(" ")[0].replace(",",""))

# website_link="http://orteil.dashnet.org/cookieclicker/"
website_link="http://ozh.github.io/cookieclicker/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver=webdriver.Chrome(options=chrome_options)

driver.get(website_link)
time.sleep(3)

lang_prompt=driver.find_element(By.ID,"langSelect-EN")
lang_prompt.click()
time.sleep(3)

cookie=driver.find_element(By.ID,"bigCookie")

duration_seconds = 300
end_time = time.time() + duration_seconds

buy_timer=time.time()+10

while time.time() < end_time:
    cookie.click()
    if time.time() > buy_timer:
        buy()
        buy_timer = time.time() + 10

# final_score()
driver.quit()