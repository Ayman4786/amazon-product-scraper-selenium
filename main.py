from scraper.browser import run_driver
from scraper.amazon import search_product, go_to_next_page
from scraper.product_parser import get_products

from exporters.csv_exporter import save_csv
from exporters.json_exporter import save_json
from exporters.excel_exporter import save_excel

from summary.summary_generator import generate_summary


def main():

    product_name = input("What do you want to search on Amazon? : ").strip()

    page_count = int(
        input("How many pages do you want to scrape? : ")
    )

    file_format = input(
        "Choose output format (csv/json/excel/all): "
    ).strip().lower()

    all_products = []

    driver = run_driver()

    try:

        search_product(
            driver,
            product_name
        )

        for page in range(page_count):

            print(f"Scraping page {page + 1}...")

            products = get_products(driver)

            all_products.extend(products)

            if page < page_count - 1:

                has_next = go_to_next_page(driver)

                if not has_next:
                    print("No more pages available.")
                    break

        if file_format == "csv":
            save_csv(all_products)

        elif file_format == "json":
            save_json(all_products)

        elif file_format == "excel":
            save_excel(all_products)

        elif file_format =="all":
            save_csv(all_products)
            save_json(all_products)
            save_excel(all_products)


        else:
            print("Invalid format selected.")

        generate_summary(all_products)

        print("Scraping completed successfully.")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()