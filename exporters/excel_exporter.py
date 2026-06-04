import pandas as pd


def save_excel(products, filename="output/products.xlsx"):
    df = pd.DataFrame(products)

    df.to_excel(
        filename,
        index=False
    )

    print(f"Excel file saved successfully: {filename}")