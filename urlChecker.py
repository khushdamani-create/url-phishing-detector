import pandas as pd
import numpy as np
import tldextract
import re

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score

from sklearn.metrics import confusion_matrix

df = pd.read_csv("phishing_urls.csv")


def url_length(url):
    return len(url)

def number_dots(url):
    count = 0
    for char in url:
        if char == ".":
            count += 1
    return count 

def number_hyphens(url):
    count = 0
    for char in url:
        if char == "-":
            count += 1
    return count

def number_digits(url):
    count = 0
    for char in url:
        if char.isdigit():
            count += 1
    return count

def domain_length(url: str) -> int:
    extracted = tldextract.extract(url)
    domain = extracted.registered_domain
    return len(domain)

def number_specialchars(url):
    count = 0 
    for char in url:
        if not char.isalnum():
            count += 1
    return count
 

def has_at(url):
    if "@" in url:
        return True
    else:
        return False

def has_ip(url):
     return int(bool(re.search(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", url)))

def all_features(url):
    return {
        "url_length": url_length(url),
        "number_dots": number_dots(url),
        "number_hyphens": number_hyphens(url),
        "number_digits": number_digits(url),
        "domain_length": domain_length(url),
        "number_specialchars": number_specialchars(url),
        "has_IP": has_ip(url),
        "has_@": has_at(url),
    }


# these are the features the model will be learning from
x = pd.DataFrame(list(df["url"].apply(all_features)))
# this is what the model will predict 
y = df["label"]
# It will train on 80% of the data and then be tested on the remaining 20%
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, random_state = 100)
# Random forest created 
model = RandomForestClassifier(n_estimators=100, random_state=100)
# This is where it learns
model.fit(X_train, y_train)
# After training the model, make it predict unseen URLs
predictions = model.predict(X_test)
# Compare predictions to real answer
accuracy = accuracy_score(y_test, predictions)


importance = pd.DataFrame({
    "Feature": x.columns,
    "Importance": model.feature_importances_
})



def check_url(url):
    features = pd.DataFrame([all_features(url)])
    features = features[x.columns]
    pred = model.predict(features)[0]
    return "SUSPICIOUS" if pred == "phishing" else "SAFE"
