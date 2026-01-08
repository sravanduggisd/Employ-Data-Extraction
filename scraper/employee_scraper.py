
import requests
import pandas as pd
from bs4 import BeautifulSoup

URL = "https://datatables.net/examples/data_sources/dom.html"

def scrape_employee_table():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "lxml")
    table = soup.find("table", {"id": "example"})
    headers = [th.text.strip() for th in table.find_all("th")]
    rows = []

    for tr in table.find("tbody").find_all("tr"):
        row_data = [td.text.strip() for td in tr.find_all("td")]
        rows.append(row_data)
    
    # Only use headers that match the number of columns in the data
    if rows:
        num_cols = len(rows[0])
        headers = headers[:num_cols] if len(headers) >= num_cols else headers

    return pd.DataFrame(rows, columns=headers)
