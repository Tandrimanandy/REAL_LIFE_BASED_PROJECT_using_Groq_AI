import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def study_assistant(topic):
    prompt = f"""
    You are an AI study assistant for college students.

    Topic:
    {topic}

    Explain the topic using the following structure:
    1. Simple Definition
    2. Easy Explanation
    3. Real-Life Example
    4. Important Points
    5. Three Interview Questions with Answers

    Use beginner-friendly language.
    Avoid unnecessary technical complexity.
    """
    
    response = client.chat.completions.create(
        model="allam-2-7b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

topic = input("Enter a topic: ")
result = study_assistant(topic)

print("\nAI Study Assistant")
print("==================")
print(result)