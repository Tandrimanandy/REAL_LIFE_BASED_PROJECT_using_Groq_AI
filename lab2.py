import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_resume_summary(skills):
    prompt = f"""
    You are an expert resume writer.

    Student skills:
    {skills}

    Create a professional resume summary for a fresher.
    Requirements:
    - 4 to 5 sentences
    - Professional language
    - Suitable for an IT job
    - Do not exaggerate skills
    - Mention willingness to learn
    """
    
    response = client.chat.completions.create(
        model="allam-2-7b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

skills = input("Enter your skills: ")
summary = generate_resume_summary(skills)

print("\nGenerated Resume Summary:")
print(summary)