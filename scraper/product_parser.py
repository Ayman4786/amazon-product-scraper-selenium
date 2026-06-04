from selenium.webdriver.common.by import By


def get_products(driver):
    title_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "div[data-cy='title-recipe']"
    )

    price_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "span.a-price"
    )

    rating_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "span.a-icon-alt"
    )

    delivery_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "div[data-cy='delivery-recipe']"
    )

    image_elements = driver.find_elements(
        By.CSS_SELECTOR,
        "img.s-image"
    )

    products = []

    for title, price, rating, delivery, image in zip(
        title_elements,
        price_elements,
        rating_elements,
        delivery_elements,
        image_elements
    ):

        product_title = title.text.strip()

        product_price = price.text.strip()

        if not product_price:
            continue

        products.append(
            {
                "title": product_title,
                "price": product_price,
                "rating": rating.text.strip(),
                "delivery_details": delivery.text.strip(),
                "image_url": image.get_attribute("src")
            }
        )

    return products