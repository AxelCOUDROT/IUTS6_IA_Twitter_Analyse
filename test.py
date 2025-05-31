# Fichier créé par Axel COUDROT alias axelc le 30/05/2025
import requests
import certifi

url = "https://twitter.com"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, verify=certifi.where())
print(response.status_code)  # Doit être 200
print(response.text[:200])   # Aperçu du HTML
