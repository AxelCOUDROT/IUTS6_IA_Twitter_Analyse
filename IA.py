# Fichier créé par Axel COUDROT alias axelc le 31/05/2025
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder
import joblib
import seaborn as sns
import matplotlib.pyplot as plt
import re

# 🔹 Étape 1 : Charger les données
df = pd.read_csv("tweets_brexit.csv", sep=';', encoding='ISO-8859-1')

# 🔹 Étape 2 : Nettoyer et préparer les données
df = df[['Hit Sentence', 'Label']].dropna()

# Nettoyage simple des tweets
def clean_text(text):
    text = re.sub(r"http\S+", "", text)  # Remove URLs
    text = re.sub(r"@\w+", "", text)     # Remove mentions
    text = re.sub(r"#\w+", "", text)     # Remove hashtags
    text = re.sub(r"[^a-zA-Z\s]", "", text)  # Remove special chars
    text = text.lower()
    return text

df['Hit Sentence'] = df['Hit Sentence'].apply(clean_text)

# Encodage des labels si nécessaire
if df['Label'].dtype == 'object':
    encoder = LabelEncoder()
    df['Label'] = encoder.fit_transform(df['Label'])
    joblib.dump(encoder, 'label_encoder.joblib')
else:
    encoder = None

# 🔹 Étape 3 : Séparer les données
X_train, X_test, y_train, y_test = train_test_split(df['Hit Sentence'], df['Label'], test_size=0.2, random_state=42)

# 🔹 Étape 4 : Pipeline de classification
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english', max_features=5000)),
    ('clf', LogisticRegression(max_iter=1000))
])

# 🔹 Étape 5 : Entraîner le modèle
pipeline.fit(X_train, y_train)

# 🔹 Étape 6 : Évaluer le modèle
y_pred = pipeline.predict(X_test)

print("\nClassification Report :")
print(classification_report(y_test, y_pred))

# 🔹 Matrice de confusion
conf_matrix = confusion_matrix(y_test, y_pred)
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues')
plt.title("Matrice de confusion")
plt.xlabel("Prédit")
plt.ylabel("Réel")
plt.show()

# 🔹 Étape 7 : Sauvegarder le modèle
joblib.dump(pipeline, 'sentiment_brexit_model.joblib')

# 🔹 Étape 8 : Tester un tweet
def test_tweet(tweet):
    cleaned = clean_text(tweet)
    model = joblib.load('sentiment_brexit_model.joblib')
    prediction = model.predict([cleaned])[0]
    if encoder:
        label = encoder.inverse_transform([prediction])[0]
    else:
        label = prediction
    return label

# Exemple de test
tweet_test = "Brexit is the best thing that happened to the UK!"
print("Tweet :", tweet_test)
print("Sentiment prédit :", test_tweet(tweet_test))
