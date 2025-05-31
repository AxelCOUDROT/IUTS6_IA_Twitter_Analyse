# Fichier créé par Axel COUDROT alias axelc le 30/05/2025
from Scweet.scweet import Scweet

scweet = Scweet(proxy=None, cookies=None, cookies_path='cookies',
                user_agent=None, disable_images=True, env_path='.env',
                n_splits=-1, concurrency=5, headless=False, scroll_ratio=100)

# Scrape tweets
results = scweet.scrape(
  since="2011-01-01",
  until="2025-01-01",
  words=["minecraft"],
  lang="fr",
  limit=20,
  minlikes=100,
  save_dir='outputs',
  custom_csv_name='minecraft.csv'
)
print(len(results))