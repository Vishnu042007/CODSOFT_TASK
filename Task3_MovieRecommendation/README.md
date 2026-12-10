# 🎬 Movie Recommendation System

## 📌 Project Overview
The Movie Recommendation System is a Python-based application that recommends movies based on the genre similarity of a selected movie.

It uses Content-Based Filtering to identify and suggest movies with similar genres.

## 🚀 Features
- Select a movie from a dropdown menu.
- Get five movie recommendations.
- Calculate movie similarity using Cosine Similarity.
- Simple and interactive Streamlit interface.

## 🛠️ Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit

## 🧠 Machine Learning Concepts
- Content-Based Filtering
- CountVectorizer
- Cosine Similarity

## 📂 Project Structure
```text
Task3_MovieRecommendation/
│
├── movie_recommendation.py
└── README.md
```

## ⚙️ Installation

Install the required libraries:

```bash
pip install pandas scikit-learn streamlit
```

## ▶️ How to Run

Run the following command in the terminal:

```bash
python -m streamlit run movie_recommendation.py
```

The application will open in your web browser.

## 📊 How It Works
1. The user selects a movie.
2. The system reads the movie's genre.
3. CountVectorizer converts genres into numerical features.
4. Cosine Similarity calculates similarity between movies.
5. The system displays five similar movie recommendations.

## 🎯 Learning Outcomes
- Understanding recommendation systems.
- Learning content-based filtering.
- Working with Pandas and Scikit-learn.
- Building an interactive application using Streamlit.

## 👨‍💻 Internship
**CODSOFT Artificial Intelligence Internship**

**Task 3: Movie Recommendation System**
