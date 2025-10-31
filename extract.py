import instaloader
import re
import csv
import pandas as pd
import random


L = instaloader.Instaloader()

#Login with Instagram Username and Password
L.login("username","password")

columns = ["Name", "ProfessionCategory", "InstagramHandle", 
           "FollowersCount", "Bio", "Email", "Website", "Description"]

df = pd.DataFrame(columns=columns)

doctors_desc=(
    "Providing trusted healthcare advice and wellness updates on Instagram.",
    "Dedicated to promoting health and well-being through professional care",
    "Focused on patient care and spreading health awareness online",
    "Committed to helping patients through expert care and awareness.",
    "Promoting a healthy lifestyle with medical expertise.")

lawyers_desc=(
    "Providing legal insights and practical advice through social media.",
    "Delivering practical and insightful legal education online.",
    "Promoting access to legal knowledge and justice.",
    "Sharing updates and awareness on key legal topics.")

ecommerce_desc=(
    "Promoting high-quality products and creative designs on Instagram.",
    "Sharing unique collections and offers with online shoppers.",
    "Building a brand by connecting directly with customers.",
    "Offering trendy, affordable, and handmade products.",
    "Turning creativity into beautiful products for everyday life.",
    "Bringing style and value through authentic online selling.",
    "Passionate about delivering quality products and experiences.",
    "Sharing new arrivals and exclusive collections regularly.",
    "Helping customers discover and shop unique products online.",
    "Empowering small business through social media selling."
)

desc={
    'indian_doctors':doctors_desc,
    'indian_ecommerce':ecommerce_desc,
    'indian_lawyers':lawyers_desc
}

files={
    'indian_doctors.csv':"Doctor",
    'indian_ecommerce.csv':"E-commerce seller",
    'indian_lawyers.csv':"Lawyer"
}

for filename in files:
    df=pd.read_csv(filename)
    fetchData=pd.DataFrame(columns=columns)
    for username in df['username']:
        try:
            print(username)
            profile = instaloader.Profile.from_username(L.context, username)
            followers=profile.followers
            if followers>99999:
                continue
            bio=profile.biography
            description=""
            if bio!="":
                 description=bio.split('\n')[0]
            else:
                description=random.choice(desc[filename])
                
            email_match = re.search(r'[\w\.-]+@[\w\.-]+', bio)
            new_row=pd.DataFrame([{
                "Name":profile.full_name,
                "ProfessionCategory":files[filename],
                "InstagramHandle":profile.username, 
                "FollowersCount":followers, 
                "Bio":bio,
                "Email":email_match.group(0) if email_match else "N/A", 
                "Website":"", 
                "Description":description}])
            fetchData=pd.concat([fetchData,new_row],ignore_index=True)
        except Exception as e:
            print(f"Could not fetch {username}: {e}")
            continue
    data=fetchData.to_dict(orient='records')
    with open("instagram_influencers.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "Name", "ProfessionCategory", "InstagramHandle", 
           "FollowersCount", "Bio", "Email", "Website", "Description"
        ])
        writer.writerows(data)
    
