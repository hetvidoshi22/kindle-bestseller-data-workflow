import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

URL = "https://www.amazon.com/Best-Sellers-Kindle-Store-Paranormal-Romance/zgbs/digital-text/158566011"

headers = {
    "User-Agent": "Mozilla/5.0"
}

# -------------------------------
# STEP 1: SCRAPE BESTSELLER PAGE
# -------------------------------

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

books = []

items = soup.select(".zg-grid-general-faceout")

for i, item in enumerate(items, start=1):

    # Title
    title_tag = item.select_one("img")
    title = title_tag["alt"] if title_tag else None

    # Author
    author_tag = item.select_one(".a-row.a-size-small .a-link-child")
    author = author_tag.text.strip() if author_tag else None

    # Rating
    rating_tag = item.select_one(".a-icon-alt")
    rating = rating_tag.text.split()[0] if rating_tag else None

    # Reviews
    reviews_tag = item.select_one("a.a-size-small.a-link-normal")
    reviews = reviews_tag.text.strip().replace(",", "") if reviews_tag else None

    # Price
    price_tag = item.select_one(".p13n-sc-price")
    price = price_tag.text.strip() if price_tag else None

    # Book URL
    link_tag = item.select_one("a")
    book_url = "https://amazon.com" + link_tag["href"] if link_tag else None

    books.append({
        "Rank": i,
        "Title": title,
        "Author": author,
        "Rating": rating,
        "Reviews": reviews,
        "Price": price,
        "URL": book_url
    })

df = pd.DataFrame(books)


# --------------------------------
# STEP 2: SCRAPE INDIVIDUAL PAGES
# --------------------------------

def extract_book_details(book_url):

    try:
        r = requests.get(book_url, headers=headers)
        page = BeautifulSoup(r.text, "html.parser")

        description = None
        publisher = None
        pub_date = None

        # Description
        desc_tag = page.select_one("#bookDescription_feature_div")
        if desc_tag:
            description = desc_tag.text.strip()

        # Publisher & Publication Date
        details = page.select("#detailBullets_feature_div li")

        for li in details:
            text = li.text.strip()

            if "Publisher" in text:
                publisher = text.split(":")[-1].strip()

            if "Publication date" in text:
                pub_date = text.split(":")[-1].strip()

        return description, publisher, pub_date

    except:
        return None, None, None


descriptions = []
publishers = []
dates = []

for url in df["URL"]:

    d, p, dt = extract_book_details(url)

    descriptions.append(d)
    publishers.append(p)
    dates.append(dt)

    time.sleep(1)   # polite delay

df["Description"] = descriptions
df["Publisher"] = publishers
df["Publication_Date"] = dates


# -------------------------------
# STEP 3: CLEAN DATA
# -------------------------------

df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

df["Reviews"] = (
    df["Reviews"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce")

df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df["Publication_Date"] = pd.to_datetime(df["Publication_Date"], errors="coerce")


# -------------------------------
# STEP 4: EXPORT DATASET
# -------------------------------

df.to_csv("paranormal_books_dataset.csv", index=False)

print("Final dataset saved successfully")