from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 
import random

delay = random.uniform(2, 4)


def human_scroll(driver):
    driver.execute_script(
        f"window.scrollBy(0,{random.randint(300,600)});"
    )

    time.sleep(random.uniform(2,4))


def search_product(driver, product_name):
    driver.get("https://www.amazon.in/")

    time.sleep(6)
    search_box = driver.find_element(By.ID, "twotabsearchtextbox")
    time.sleep(delay)
    search_box.send_keys(product_name)

    search_button = driver.find_element(By.ID, "nav-search-submit-button")
    time.sleep(delay)
    search_button.click()

    time.sleep(delay)
    human_scroll(driver)


def go_to_next_page(driver):
    wait = WebDriverWait(driver, 30)

    try:
        time.sleep(delay)
        next_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a.s-pagination-next")
            )
        )
        time.sleep(delay)
        driver.execute_script(
            "arguments[0].click();",
            next_button
        )

        time.sleep(delay)
        human_scroll(driver)

        return True

    except:
        return False