import pandas as pd
url = "https://example.com/table"
tables = pd.read_html(url)
print(tables[0].head())
