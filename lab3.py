# AI Meeting Summary Generator

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_meeting(meeting_text):
    prompt = f"""
    You are an AI meeting assistant.

    Analyze the following meeting transcript:
    {meeting_text}

    Generate the following:
    1. Meeting Summary
    2. Important Decisions
    3. Action Items
    4. Person Responsible

    Use simple and professional language.
    """
    
    response = client.chat.completions.create(
        model="allam-2-7b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

meeting = """
Manager: We need to complete the website by Friday.
Developer: The login module is almost complete.
Tester: I will start testing on Thursday.
Manager: Please fix all critical bugs before Friday.
Developer: I will complete the remaining API work tomorrow.
"""

result = summarize_meeting(meeting)

print("\nAI Meeting Summary")
print("------------------")
print(result)