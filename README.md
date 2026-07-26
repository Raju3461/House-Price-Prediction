# 🏠 House Price Prediction System

A Machine Learning web application that predicts house prices based on user-provided house features. The application is built using **Python**, **Scikit-learn**, **Django**, and **Bootstrap**, providing a clean web interface and storing prediction history in a database.
---
## 🌐 Live Demo

🔗 **Live Website:**  
https://house-price-prediction-ym5r.onrender.com

🔗 **GitHub Repository:**  
https://github.com/Raju3461/House-Price-Prediction

---
## 🚀 Features

- 🏠 Predict house prices using Machine Learning
- 📊 Linear Regression prediction model
- 💻 Responsive Bootstrap 5 user interface
- 💾 Stores every prediction in the database
- 📜 View prediction history
- ℹ️ About page with project details
- 🔐 Django Admin support
- ☁️ Deployed on Render

---
# Technologies Used

### Programming Language

- Python

### Machine Learning

- Scikit-learn
- NumPy
- Pandas
- Joblib

### Web Development

- Django
- Bootstrap 5
- HTML5
- CSS3

### Database

- SQLite

### Version Control & Deployment

- Git
- GitHub
- Render

---

# 🤖 Machine Learning Model

### Algorithm

- Linear Regression

### Target Variable

- House Price

### Input Features

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Main Road
- Guest Room
- Basement
- Hot Water Heating
- Air Conditioning
- Preferred Area
- Furnishing Status

---

# 📊 Model Performance

| Metric | Value |
|---------|-------|
| R² Score | **0.6495** |
| Mean Absolute Error (MAE) | **979,679.69** |
| Root Mean Squared Error (RMSE) | **1,331,071.42** |

---

# 📂 Project Structure

House-Price-Prediction/
│
├── data/
│   └── raw/
│       └── Housing.csv
│
├── models/
│   └── house_price_model.pkl
│
├── notebooks/
│   └── house_price_prediction.ipynb
│
├── predictor/
│   ├── migrations/
│   ├── templates/
│   │   └── predictor/
│   │       ├── index.html
│   │       ├── history.html
│   │       └── about.html
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── admin.py
│
├── house_price/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Raju3461/House-Price-Prediction.git
```

---

## 2️⃣ Move into the Project Folder

```bash
cd House-Price-Prediction
```

---

## 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

---

## 4️⃣ Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## 5️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

---

## 6️⃣ Apply Database Migrations

```bash
python manage.py migrate
```

---

## 7️⃣ Start the Development Server

```bash
python manage.py runserver
```

---

## 8️⃣ Open in Browser

```
http://127.0.0.1:8000/
```

---

# 📸 Screenshots

## 🏠 Home Page


![Home Page](images/homePage.png)

---

## 💰 Prediction Result

![Prediction](images/exe.png)

---

## 📜 Prediction History

![History](images/history.png)

---

## ℹ️ About Page

![About](images/about.png)

---

# 📚 What I Learned

During this project I learned:

- Machine Learning model training using Scikit-learn
- Data preprocessing and feature engineering
- Saving trained models using Joblib
- Building web applications using Django
- Creating responsive interfaces using Bootstrap
- Working with SQLite databases
- Git and GitHub version control
- Deploying Django applications on Render
- Debugging deployment issues
- Integrating Machine Learning with Web Development

---

# 🔮 Future Improvements

- Add multiple Machine Learning algorithms
- Improve prediction accuracy
- User authentication and login system
- Export prediction history to CSV
- Interactive charts and analytics dashboard
- House image upload feature
- REST API using Django REST Framework
- Deploy with PostgreSQL database

---

# 👨‍💻 Author

## K. V. Raju

**B.Tech – Computer Science Engineering**

Machine Learning | Python | Django | AI Enthusiast

GitHub:
https://github.com/Raju3461

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---

# 📄 License

This project is created for educational and portfolio purposes.
