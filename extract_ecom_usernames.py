from serpapi import GoogleSearch
import re
import time
import csv

API_KEY = "SERAPI KEY"

queries = [
    'site:instagram.com "online store" "India"',
    'site:instagram.com "ecommerce" "India"',
    'site:instagram.com "handmade products" "India"',
    'site:instagram.com "shop now" "India"',
    'site:instagram.com "buy online" "India"',
    'site:instagram.com "small business" "India"',
    'site:instagram.com "dropshipping" "India"',
    'site:instagram.com "local shop" "India"'
]

usernames = set()

for q in queries:
    print(f"Searching: {q}")
    params = {
        "engine": "google",
        "q": q,
        "num": 100,
        "api_key": API_KEY,
        "google_domain": "google.co.in", 
        "gl": "in",                      
        "hl": "en"                       
    }

    try:
        search = GoogleSearch(params)   
        results = search.get_dict()     
    except Exception as e:
        print(f"Error fetching results for '{q}': {e}")
        continue  

    for r in results.get("organic_results", []):
        link = r.get("link", "")
        m = re.search(r"instagram\.com/([^/?#]+)/?", link)
        if m:
            user = m.group(1)
            if user.lower() not in ["p", "explore", "reel", "stories"]:
                usernames.add(user.lower())

    if len(usernames) >= 50:
        break

    time.sleep(1)  

with open("indian_ecommerce.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["username"])
    for u in list(usernames)[:50]:
        writer.writerow([u])

print(f"\nSaved {len(usernames)} usernames to indian_ecommerce.csv")
