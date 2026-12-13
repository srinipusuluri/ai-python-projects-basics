#!pip install requests beautifulsoup4  # remove comment to install in case you get an error
import requests  # External library for HTTP requests
from bs4 import BeautifulSoup  # External HTML parser
url = input("Enter a public webpage URL: ")  # Read URL
response = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})  # Download page
response.raise_for_status()  # Raise an error for unsuccessful HTTP status
page = BeautifulSoup(response.text, "html.parser")  # Parse HTML text
if page.title:  # Check whether page has a title
    print("Page title:", page.title.get_text(strip=True))  # Extract title text
else:
    print("No page title found.")
print("First 10 links:")
for link in page.find_all("a", href=True)[:10]:  # Find up to ten links
    print(link.get_text(strip=True), "->", link["href"])  # Display link text and URL
