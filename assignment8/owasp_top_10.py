from IPython.core.display_functions import display
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd
import json

#----------Task 6: Scraping Structured Data----------
driver = webdriver.Chrome()
driver.get("https://top10.owasp.org/2025/")
items = driver.find_elements(By.XPATH, "//a[contains(text(), '2025')]")[:10]


owasp_results = []
for item in items:
    title = item.text.strip()
    link = item.get_attribute("href")
    if title and link:
        owasp_results.append({"Title": title, "Link": link})

print(owasp_results)

#----------Task 6: Scraping Structured Data----------
import pandas as pd
df_owasp = pd.DataFrame(owasp_results)
df_owasp.to_csv("owasp_top_10.csv", index=False)
print("Saved to owasp_top_10.csv")


driver.quit()