# Fichier créé par Axel COUDROT alias axelc le 30/05/2025
import os
import certifi
import requests

print(requests.get("https://twitter.com", verify=certifi.where()))
os.environ['SSL_CERT_FILE'] = certifi.where()
import snscrape.modules.twitter as sntwitter
import pandas as pd
from datetime import datetime

all_tweets = []

# Années de 2011 à 2023 (2024 exclus)
for year in range(2013, 2024):
    since = f"{year}-01-01"
    until = f"{year + 1}-01-01"
    query = f"minecraft lang:fr since:{since} until:{until}"
    print(f"Récupération pour {year}...")

    # Limite par année (ajustable)
    yearly_limit = 300

    for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
        if i >= yearly_limit:
            break
        all_tweets.append({
            'year': year,
            'date': tweet.date,
            'username': tweet.user.username,
            'display_name': tweet.user.displayname,
            'content': tweet.content,
            'url': tweet.url
        })

# Sauvegarde en CSV
df = pd.DataFrame(all_tweets)
df.to_csv("tweets_minecraft_2011_2023.csv", index=False, encoding="utf-8")
print(f"{len(df)} tweets exportés dans 'tweets_minecraft_2011_2023.csv'")
