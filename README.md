# Social Media Sentiment Analyzer

An AI-powered sentiment analysis web application that predicts whether a text statement is:

- Positive 😊
- Negative 😢
- Neutral 😐

The project analyzes both cricket-related opinions and general emotional text using Machine Learning and Natural Language Processing (NLP).

---

# 🚀 Features

- AI-based sentiment prediction
- Cricket mode toggle
- General sentiment analysis
- Dynamic glowing UI effects
- Streamlit frontend
- TF-IDF text vectorization
- Logistic Regression model
- Real-time predictions

---

# 🧠 Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- TF-IDF Vectorizer
- Logistic Regression
- Pickle
- Jupyter Notebook

---

# 📂 Project Structure

```plaintext
Cricket_Sentiment_Project/
│
├── training.ipynb
├── app.py
├── Tweets.csv

Dataset Source:
Kaggle Twitter Sentiment Dataset

Dataset contains:

Tweets
Sentiment labels
Positive, Negative, Neutral classes

Machine Learning Workflow
Data preprocessing
Text cleaning
TF-IDF vectorization
Train-test split
Logistic Regression model training
Accuracy evaluation
Save model using pickle
Deploy with Streamlit

Preprocessing Steps
Removed null values
Lowercase conversion
Removed special characters
Removed URLs
Removed mentions (@username)

Model Used
Logistic Regression

Why?

Fast
Efficient
Good for text classification
Works well for NLP tasks

TF-IDF Vectorization

TF-IDF (Term Frequency - Inverse Document Frequency) converts text into numerical vectors based on word importance.

This allows the machine learning model to understand text data.

Frontend

The frontend is built using Streamlit and includes:

Neon purple-black UI
Dynamic sentiment glow effects
Interactive prediction system
Cricket mode

How to Run the Project
1. Install Required Libraries
pip install pandas scikit-learn streamlit

Run the Streamlit App
streamlit run app.py

Example Inputs
Positive
Pakistan played an amazing match today
Negative
That was a pathetic fielding effort
Neutral
The match starts at 7 PM
├── sentiment_model.pkl
├── vectorizer.pkl
└── README.md
