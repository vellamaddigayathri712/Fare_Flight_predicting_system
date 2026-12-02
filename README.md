# Fare_Flight_predicting_system

# ✈️ Flight Fare Prediction Platform

A Machine Learning-based web application that predicts flight ticket prices using historical flight data. The platform also provides prediction history, fare analytics, fare-drop detection, and email notifications.

## 📌 Project Overview

Flight ticket prices fluctuate frequently, making it difficult for travelers to identify suitable booking prices.

The Flight Fare Prediction Platform uses Machine Learning to estimate flight ticket fares and provides users with tools to monitor fare changes.

## 🎯 Objectives

- Predict flight ticket prices using Machine Learning.
- Analyze historical flight fare data.
- Provide estimated ticket prices based on flight details.
- Store prediction history.
- Detect significant fare reductions.
- Send email notifications when fares drop by 10% or more.
- Display fare statistics using an analytics dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Fare prediction algorithm |
| SQLite | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Interactive functionality |
| Chart.js | Graph visualization |
| Gmail SMTP | Email notifications |
| Pickle | Saving and loading the ML model |
| Werkzeug | Password hashing |
| Windows Task Scheduler | Automatic fare monitoring |

## 📊 Dataset Description

Dataset: `Flight_Fare.xlsx`

- Total records: 10,683
- Total columns: 11
- Target variable: Price

Important features include:

- Airline
- Date of Journey
- Source
- Destination
- Route
- Departure Time
- Arrival Time
- Duration
- Total Stops
- Additional Information
- Price

## 🤖 Machine Learning Algorithm

**Random Forest Regression**

Random Forest Regression is a supervised Machine Learning algorithm that combines multiple decision trees to predict numerical values.

In this project, it is used to estimate flight ticket prices.

The model is trained using historical flight fare data and saved using Pickle for future predictions.

## ✨ Features

1. User Registration and Login
2. Flight Fare Prediction
3. Prediction History
4. Analytics Dashboard
5. Average, Minimum and Maximum Fare Statistics
6. Fare Drop Detection
7. Email Notifications
8. Automatic Fare Monitoring

## 📁 Project Structure

```text
FlightFarePrediction/
│
├── dataset/
│   └── Flight_Fare.xlsx
│
├── models/
│   └── flight_model.pkl
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── history.html
│   └── alerts.html
│
├── static/
│   └── style.css
│
├── main.py
├── train_model.py
├── predict_fare.py
├── recommendation.py
├── fare_alert.py
├── email_alert.py
├── automatic_fare_monitor.py
├── database_setup.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vellamaddigayathri712/Fare_Flight_predicting_system.git
```

### 2. Open the project folder

```bash
cd Fare_Flight_predicting_system
```

### 3. Install required libraries

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
python database_setup.py
```

### 5. Train the Machine Learning model

```bash
python train_model.py
```

This generates the trained model file inside the `models` folder.

If the trained model is already included, retraining is not necessary.

### 6. Run the Flask application

```bash
python main.py
```

### 7. Open the application

Visit:

http://127.0.0.1:5000

## 📧 Email Configuration

The application uses Gmail SMTP to send fare-drop notifications.

Configure these environment variables before running the application:

- `SENDER_EMAIL`
- `EMAIL_APP_PASSWORD`

Use a Gmail App Password and keep it private.

Never upload email passwords or secret credentials to GitHub.

## ⏰ Automatic Fare Monitoring

The project includes an automatic fare monitoring program:

`automatic_fare_monitor.py`

Windows Task Scheduler can be configured to execute this program at scheduled intervals.

The current implementation monitors stored fare records and is not connected to a live airline fare API.

## 📈 Expected Results

- Estimated flight ticket prices.
- Saved prediction records.
- Flight fare analytics and graphs.
- Detection of significant fare reductions.
- Email notifications for qualifying fare drops.

## 🚀 Future Enhancements

- Integration with real-time flight fare APIs.
- Advanced time-series forecasting.
- Improved prediction accuracy.
- Support for multiple flight booking platforms.
- Mobile application development.
- Personalized booking recommendations.

## 👩‍💻 Author

**Gayathri Ramesh**

Project: Flight Fare Prediction Platform

Problem Statement No: 64

Registration Number: 24091A3243

## 📚 References

- Python Documentation: https://docs.python.org/3/
- Flask Documentation: https://flask.palletsprojects.com/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Scikit-learn Documentation: https://scikit-learn.org/
- SQLite Documentation: https://www.sqlite.org/docs.html
- Chart.js Documentation: https://www.chartjs.org/docs/
