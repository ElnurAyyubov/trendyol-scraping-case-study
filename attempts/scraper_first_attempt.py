import requests
from bs4 import BeautifulSoup

# NOTE:
# This approach uses requests + BeautifulSoup to parse the initial HTML.
# On modern e-commerce sites, product prices are NOT present in the static HTML.
# Prices are injected dynamically via JavaScript after page load by calling
# internal APIs from the browser.
#
# As a result, BeautifulSoup cannot extract price data because it never
# executes JavaScript and only sees the pre-rendered HTML response.
#
# This is a limitation of static HTML scraping, not a bug in BeautifulSoup.


# Data excluded for privacy reasons
headers = {
    'User-Agent' : '~~~',
    'accept-language' : '~~~',
    'accept' : '~~~',
    'origin' : '~~~',
    'priority' : '~~~',
}

def get_product_details(product_url: str) -> dict:
    # Get the product page
    page = requests.get(product_url, headers=headers)
    soup = BeautifulSoup(page.content, features='lxml')

    try: 
        # Getting brand name and title of the product
        # Returned correct values
        brand = soup.find('a', attrs={'class': 'product-title-brand-name-anchor'}).get_text().strip()
        title = soup.find('h1', attrs={'class': 'product-title'}).get_text().strip()

        # Attempt to get old_price(if present in case of discount) and current_price
        # Failed attempts, were not in lxml 
        old_price = soup.find('div', attrs={'data-testid': 'old-price'}).get_text().strip()
        current_price = soup.find('div', attrs={'data-testid': 'current-price'}).get_text().strip()

        # Basic check of discounts to print accordingly
        if(old_price != ""):
            print(title)
            print("!DISCOUNT!")
            print(f"from ${old_price} TL to ${current_price} TL")
        else:
            print(title)
            print(f"${current_price}")

    except Exception as e:
        print('Could not fetch product details')
        print(f'Failed with exception: {e}')


def main():
    url = input("Paste the TrendYol URL:")
    get_product_details(url)

if __name__ == "__main__":
    main()