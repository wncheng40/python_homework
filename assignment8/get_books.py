from IPython.core.display_functions import display
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd
import json
#-------Task 3: Write a Program to Extract this Data---------

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com/")

books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

print(f"找到 {len(books)} 本書")
results = []

for book in books:
    title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
    price = book.find_element(By.CSS_SELECTOR, "p.price_color").get_attribute("textContent")
    rating_class = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")
    rating = rating_class.split()[-1]

    results.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
    })

df = pd.DataFrame(results)
#df.to_csv("get_books.csv", index=False, encoding="utf-8-sig")
print(df)
time.sleep(2)


#----------Task 4: Write out the Data----------

# --- Task 4: Write out the Data ---
df.to_csv("get_books.csv", index=False, encoding="utf-8-sig")

with open("get_books.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=4)

# Save to CSV file )


print("\ndata saved to get_books.csv")






driver.quit()


