import requests
import os

api_key = os.getenv("CHAPTER9_API_KEY")

if not api_key:
    raise RuntimeError("API Key is missing")

headers = {
    "x-api-key": api_key
}

#url = 'http://localhost:8080/2015-03-31/functions/function/invocations'
url = 'https://k7vkrsybnj.execute-api.eu-north-1.amazonaws.com/test/predict'

request = {
    "url": "http://bit.ly/mlbookcamp-pants"
}

response = requests.post(
    url,
    json=request,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.text)