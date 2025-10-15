import requests
from config import HF_API_KEY, API

#Hugging Face API URL for emotion detection model
api_url = f"{API}"

#Use the imported API key
headers = {
    "Authorization": f"Bearer {HF_API_KEY}"
}

#Sample input
text = "I love this movie! It was fantastic."

#Send POST resquest
response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    result = response.json()
    print("DDetected emotions:")
    for emotion in result[0]:
        label = emotion['label']
        score = emotion['score']
        percentage = score * 100
        print(f"{label}: {percentage:.0f}%")
else:
    print(f"Error: {response.status_code}\nMessage: {response.text}")