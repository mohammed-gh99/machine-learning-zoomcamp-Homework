import requests
import json
import os
api_key = os.getenv("CHAPTER9_API_KEY")

if not api_key:
    raise RuntimeError("API Key is missing")

headers = {
    "x-api-key": api_key
}


#url = 'http://localhost:8080/2015-03-31/functions/function/invocations'
url = 'https://iqlif6hg5i.execute-api.eu-north-1.amazonaws.com/test/predict'
customer = {
  "customer": {
    "gender": "female",
    "seniorcitizen": 0,
    "partner": "yes",
    "dependents": "no",
    "phoneservice": "no",
    "multiplelines": "no_phone_service",
    "internetservice": "dsl",
    "onlinesecurity": "no",
    "onlinebackup": "yes",
    "deviceprotection": "no",
    "techsupport": "no",
    "streamingtv": "no",
    "streamingmovies": "no",
    "contract": "month-to-month",
    "paperlessbilling": "yes",
    "paymentmethod": "electronic_check",
    "tenure": 1,
    "monthlycharges": 29.85,
    "totalcharges": 29.85
  }
}

response = requests.post(
    url,
    json=customer,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.text)