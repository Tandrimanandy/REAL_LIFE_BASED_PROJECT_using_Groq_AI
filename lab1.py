

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_reply(complaint):
    prompt = f"""
    You are a professional customer support executive.

    Customer complaint:
    {complaint}

    Write a polite and professional response.
    The response should:
    - Apologize for the inconvenience
    - Acknowledge the problem
    - Offer a reasonable solution
    - Be friendly
    - Be less than 100 words
    """
    
    response = client.chat.completions.create(
        model="allam-2-7b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

complaint = input("Enter customer complaint: ")
reply = generate_reply(complaint)

print("\nAI Generated Response:")
print(reply)