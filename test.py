import pandas as pd

# Load the CSV
df = pd.read_csv("extracted_data.csv")

# 🔹 Show first 5 rows
print(df.head())

# 🔹 Get text from a specific page
page_num = 3
page_text = df.loc[df["page_no"] == page_num, "text"].values[0]
print(f"\nText on Page {page_num}:\n{page_text}")

# 🔹 Loop through all pages
for _, row in df.iterrows():
    print(f"\n📄 {row['filename']} - Page {row['page_no']}")
    print(row['text'])

# 🔹 Search for a keyword in all pages
keyword = "KPMG"
matches = df[df["text"].str.contains(keyword, case=False, na=False)]
print(f"\nPages containing '{keyword}':")
print(matches[["page_no", "text"]])
