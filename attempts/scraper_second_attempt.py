import requests
import re


# Selecting product to retrieve its price
product_url = "some trendyol product"

# Extract productId from URL
product_id = re.search(r"-p-(\d+)", product_url).group(1)

print("Product ID - ", product_id)

# During exploration, several internal API endpoints were identified via browser DevTools
# (e.g. pricing and installment-related services). BASE_URL variable was keeping one of the API endpoints

# These endpoints returned valid data in a browser context but responded with
# HTTP 403 errors when accessed directly via HTTP clients due to Cloudflare protection.

# This confirms that these services are internal and not intended for public consumption,
# and therefore were not used in the final solution.
BASE_URL = "~~~~"

params = {
    "productId": product_id,
    "merchantId": 0,
    "culture": "~~~"
}

# Data excluded due to privacy reasons
headers = {
    "User-Agent": "~~~",
    "Accept": "~~~",
    "Accept-Language": "~~~",
    "Referer": "~~~",
    "Origin": "~~~"
}

# Sending GET requst with params and headers to request json file with product description including price
response = requests.get(BASE_URL, json=params, headers=headers)

# STATUS: 403, Cloudfare blocked the code from getting the json
print("STATUS:", response.status_code)
print("CONTENT-TYPE:", response.headers.get("Content-Type"))
print("TEXT:", response.text[:500])


