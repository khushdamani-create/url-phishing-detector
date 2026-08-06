# URL Phishing Detector

A Python desktop application that detects whether a URL is legitimate or potentially malicious using a Random Forest machine learning model. The application includes a graphical user interface built with CustomTkinter, allowing users to analyse URLs in real time.
---

## Overview

Phishing websites often use suspicious URL patterns to trick users into revealing sensitive information. This project uses machine learning to classify URLs based on features extracted directly from the URL, without visiting the website itself.

The model was trained using a labelled phishing URL dataset and predicts whether a URL is **Safe** or **Suspicious** through a simple desktop interface.

---

## Why Random Forests

I chose a Random Forest model for two main reasons. 

- Firstly, I had previously implemented a **Naive Bayes** classifier for email phishing detection as part of a university coursework project. Building this application gave me the opportunity to explore a different machine learning algorithm and compare its performance on a different cybersecurity problem.
- Secondly, Random Forests are well suited to structured tabular data such as handcrafted URL features. They can capture non-linear relationships between features, are generally resistant to overfitting compared with a single decision tree, and often provide strong performance with minimal parameter tuning.

This project also allowed me to strengthen my understanding of feature engineering, supervised machine learning, and how machine learning techniques can be applied to practical cybersecurity problems.


---

## Features

- Predicts whether a URL is safe or suspicious
- Random Forest machine learning model built with scikit-learn
- Desktop GUI created using CustomTkinter
- Extracts multiple features from each URL before making a prediction
- Displays the model's test accuracy within the application
- Supports pressing **Enter** or clicking a button to analyse a URL

---

## Technologies Used

- Python
- scikit-learn
- pandas
- tldextract
- CustomTkinter

---

## How It Works

When a URL is entered, the application extracts several lexical features, including:

| Feature | Description |
|---------|-------------|
| URL Length | Total number of characters |
| Number of Dots | Counts '.' characters |
| Number of Hyphens | Counts '-' characters |
| Number of Digits | Counts numeric characters |
| Domain Length | Length of the registered domain |
| Special Characters | Counts non-alphanumeric characters |
| Contains '@' Symbol | Detects the presence of '@' |

These features are passed to a trained **Random Forest Classifier**, which predicts whether the URL is legitimate or phishing.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/khushdamani-create/url-phishing-detector.git
cd url-phishing-detector
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

---

## Dataset

The model was trained using a phishing URL dataset from Kaggle.

The dataset is not included in this repository. To retrain the model, download an equivalent phishing URL dataset and place it in the project directory.

---

## Machine Learning Model

- **Model:** Random Forest Classifier
- **Training/Test Split:** 80/20
- **Number of Trees:** 100
- **Features Used:** 8 handcrafted lexical URL features
- **Dataset:** Kaggle phishing URL dataset *(include a link if the licence allows)*

**Model Accuracy:** 89.21%

---

## Limitations

- The model only analyses the URL itself.
- It does not inspect webpage content, SSL certificates or domain reputation.
- Predictions depend on the quality and diversity of the training data.

---

## Future Improvements

- Compare against other ML models
- Package as a standalone executable
- Develop a browser extension
- Add more features such as IP address to improve accuracy

---

## Author

**Khush Damani**
