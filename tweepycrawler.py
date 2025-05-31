import tweepy
import csv
from datetime import datetime

# ==== Configuration ====
BEARER_TOKEN = 'AAAAAAAAAAAAAAAAAAAAAB4T2AEAAAAAnQPoDLpAwRO8lMGXjMKzv59F8QA%3DjZe3iWGjLxKXATEavamA0cbhwnfIVviFHpUzShb7l2Fzrhv2lN'

# === Requête personnalisable ===
query = 'minecraft lang:fr -is:retweet'
start_time = '2011-01-01T00:00:00Z'
end_time = '2012-01-01T00:00:00Z'
max_results = 100  # max par requête (entre 10 et 100)

# === Initialisation client Tweepy ===
client = tweepy.Client(bearer_token=BEARER_TOKEN, wait_on_rate_limit=True)

# === Lancement de la requête ===
tweets = tweepy.Paginator(
    client.search_all_tweets,  # Nécessite accès "Academic Research"
    query=query,
    start_time=start_time,
    end_time=end_time,
    tweet_fields=['created_at', 'lang', 'author_id', 'text'],
    max_results=max_results
).flatten(limit=1000)  # max total à récupérer

# === Sauvegarde CSV ===
with open('tweets_minecraft_2011.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['date', 'auteur', 'texte'])

    for tweet in tweets:
        writer.writerow([tweet.created_at, tweet.author_id, tweet.text])

print("✅ Tweets enregistrés dans tweets_minecraft_2011.csv")
