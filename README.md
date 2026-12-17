
# Email Spam Detection using Machine Learning

## Project Description
This project detects whether an email message is Spam or Not Spam using Machine Learning.

## Technologies Used
- Python
- Scikit-learn
- FastAPI
- SQLite
- Uvicorn

## Features
- Email spam prediction
- REST API
- Prediction history
- SQLite database storage

## API Endpoints
- GET / : Check API status
- POST /predict : Predict email spam
- GET /history : View prediction history

## Installation
pip install -r requirements.txt

## Run the Project
uvicorn app:app --host 0.0.0.0 --port 8000
