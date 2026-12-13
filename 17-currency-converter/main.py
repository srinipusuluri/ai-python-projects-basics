#!pip install requests  # remove comment to install in case you get an error
import requests  # External HTTP library
base = input("From currency (for example USD): ").upper()  # Normalize currency code
target = input("To currency (for example INR): ").upper()
amount = float(input("Amount: "))  # Convert amount to number
url = "https://open.er-api.com/v6/latest/" + base  # Build API URL
response = requests.get(url, timeout=20)  # Fetch rates
rate_data = response.json()  # Parse JSON response
rate = rate_data["rates"][target]  # Look up target currency rate
print("Converted amount:", round(amount * rate, 2), target)  # Calculate and display
