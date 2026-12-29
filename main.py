import os

from mistralai import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-5-0-flash",
    messages=[
        {
            "role": "user",
            "content": "Bonjour ! Peux-tu te présenter en une phrase ?",
        }
    ],
)

print(response.choices[0].message.content)
