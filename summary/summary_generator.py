def generate_summary(products, filename="output/summary.txt"):

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        for idx, product in enumerate(products, start=1):

            title = product["title"]
            price = product["price"]
            rating = product["rating"]
            image_url = product["image_url"]

            file.write(f"{idx}. {title}\n")
            file.write(f"   Price: {price}\n")
            file.write(f"   Rating: {rating}\n")
            file.write(f"   Image URL: {image_url}\n")
            file.write("\n")