import pandas as pd


def save_csv(products, filename="output/products.csv"):
    df = pd.DataFrame(products)

    df.to_csv(
        filename,
        index=False,
        encoding="utf-8"
    )

    print(f"CSV saved successfully: {filename}")