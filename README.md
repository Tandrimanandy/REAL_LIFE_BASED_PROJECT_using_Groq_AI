#     : REAL_LIFE_BASED_PROJECT_using_GROQ_AI :


<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://groq.com/"><img src="https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge&logoColor=white" alt="Groq API"></a>
  <a href="https://pypi.org/project/groq/"><img src="https://img.shields.io/badge/groq-SDK-F55036?style=for-the-badge&logoColor=white" alt="Groq Python SDK"></a>
  <a href="https://pypi.org/project/python-dotenv/"><img src="https://img.shields.io/badge/python--dotenv-ECD53F?style=for-the-badge&logoColor=black" alt="python-dotenv"></a>
  <a href="https://console.groq.com/"><img src="https://img.shields.io/badge/Groq%20Console-F55036?style=for-the-badge&logoColor=white" alt="Groq Console"></a>
  <a href="https://code.visualstudio.com/"><img src="https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="VS Code"></a>
  <a href="https://pip.pypa.io/"><img src="https://img.shields.io/badge/pip-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="pip"></a>
  <a href="https://git-scm.com/"><img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"></a>
  <a href="https://github.com/"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
</p>

<h1 align="center">GENAI: Real-Life Generative AI Projects with Groq</h1>

<p align="center">
  A collection of five practical Python applications that use the Groq API to solve everyday business and academic tasks, from customer support replies to meeting summaries and study notes.
</p>

---

## Table of Contents

- [Overview](#overview)
- [Projects at a Glance](#projects-at-a-glance)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Code Explanation](#code-explanation)
- [Output](#output)
- [Troubleshooting](#troubleshooting)
- [Security Notes](#security-notes)
- [Roadmap](#roadmap)
- [License](#license)
- [Acknowledgments](#acknowledgments)

---

## Overview

This repository contains five independent Python scripts (`lab1.py` to `lab5.py`) and one helper script (`groq_model.py`). Each lab follows the same pattern: it takes input from the user, wraps that input inside a carefully written instruction (a *prompt*), sends the prompt to a model hosted on Groq, and prints the generated text.

The projects are designed to show how generative AI can be applied to real situations rather than abstract examples. Every lab has a clear purpose, a defined output format, and explicit rules that guide the AI's response.

## Projects at a Glance

| Lab | File | Real-Life Use Case | Input | Output |
|-----|------|--------------------|-------|--------|
| 1 | `lab1.py` | AI Customer Support Reply Generator | Customer complaint | Polite reply under 100 words |
| 2 | `lab2.py` | AI Resume Improvement Assistant | Student skills | Professional 4 to 5 sentence resume summary |
| 3 | `lab3.py` | AI Meeting Summary Generator | Meeting transcript | Summary, decisions, action items, and owners |
| 4 | `lab4.py` | AI Product Description Generator | Product name and features | E-commerce description under 150 words |
| 5 | `lab5.py` | AI Study Assistant | Any topic | Definition, explanation, example, key points, and interview questions |
| Helper | `groq_model.py` | Model List | None | List of model IDs available to your API key |

---

## How It Works

Every lab in this repository follows the same flow:

```mermaid
flowchart LR
    A[User enters input in terminal] --> B[Script builds a prompt using an f-string]
    B --> C[Groq client sends the request to the Groq API]
    C --> D[Groq-hosted model generates the text]
    D --> E["response.choices[0].message.content extracts the answer"]
    E --> F[print displays the result]
```

The key idea is that the quality of the output depends heavily on the quality of the prompt. Each lab therefore defines a role for the AI, supplies the user's data, and lists specific requirements such as length, tone, and structure.

---

## Tech Stack

Each technology below links to its official website or documentation.

| Technology | Purpose in This Project | Official Link |
|------------|-------------------------|---------------|
| Python | Core programming language for all scripts | [python.org](https://www.python.org/) |
| Groq API | Fast inference service that runs the language model and generates the text | [groq.com](https://groq.com/) and [console.groq.com/docs](https://console.groq.com/docs) |
| Groq Python SDK (`groq`) | Python library used to call the Groq API | [pypi.org/project/groq](https://pypi.org/project/groq/) |
| python-dotenv | Loads the API key from a `.env` file | [pypi.org/project/python-dotenv](https://pypi.org/project/python-dotenv/) |
| Groq Console | Creates and manages the Groq API key | [console.groq.com](https://console.groq.com/) |
| VS Code | Recommended code editor | [code.visualstudio.com](https://code.visualstudio.com/) |
| pip | Installs Python packages from `requirements.txt` | [pip.pypa.io](https://pip.pypa.io/) |
| Git and GitHub | Version control and project hosting | [git-scm.com](https://git-scm.com/) and [github.com](https://github.com/) |

---

## Project Structure

```
GENAI/
├── lab1.py            # AI Customer Support Reply Generator
├── lab2.py            # AI Resume Improvement Assistant
├── lab3.py            # AI Meeting Summary Generator
├── lab4.py            # AI Product Description Generator
├── lab5.py            # AI Study Assistant
├── groq_model.py      # Lists the models available to your Groq API key
├── outputs/           # Terminal output screenshots (lab1.png to lab5.png)
├── requirements.txt   # Python dependencies
├── .env               # Local secret file (not committed to GitHub)
├── .gitignore         # Files Git should ignore
└── README.md          # Project documentation
```

---

## Prerequisites

- Python 3.9 or newer (the project was developed and tested with Python 3.13)
- A free Groq account to create an API key
- An internet connection
- Optional: VS Code, Anaconda, or any terminal of your choice

---

## Installation and Setup

### Step 1: Get the Code

```bash
git clone https://github.com/<your-username>/GENAI.git
cd GENAI
```

### Step 2: Create a Virtual Environment

A virtual environment keeps this project's packages separate from the rest of your system.

**Option A: Conda (used during development)**

```bash
conda create -n batch3_ai python=3.13 -y
conda activate batch3_ai
```

**Option B: Built-in venv on Windows (PowerShell)**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Option B: Built-in venv on macOS or Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install the Dependencies

```bash
pip install -r requirements.txt
```

This installs the two packages listed in `requirements.txt`:

- `groq` for calling the Groq API
- `python-dotenv` for reading the `.env` file

### Step 4: Create a Groq API Key

1. Open the [Groq Console](https://console.groq.com/).
2. Sign in or create a free account.
3. Open the [API Keys](https://console.groq.com/keys) page and select **Create API Key**.
4. Copy the key. You will need it in the next step. Groq shows the full key only once.

### Step 5: Create the `.env` File

Create a file named `.env` in the root of the project folder and add your key:

```env
GROQ_API_KEY=your_api_key_here
```

Do not add quotation marks or spaces around the `=` sign.

---

## Usage

Run any lab from the project folder:

```bash
python lab1.py
python lab2.py
python lab3.py
python lab4.py
python lab5.py
```

To see which models your API key can use, run the helper script:

```bash
python groq_model.py
```

### Example: Lab 1 (Customer Support)

```text
Enter customer complaint: my ordered product was damaged

AI Generated Response:
<polite reply of fewer than 100 words>
```

### Example: Lab 2 (Resume Summary)

```text
Enter your skills: python,java,sql

Generated Resume Summary:
<professional summary of 4 to 5 sentences>
```

### Example: Lab 3 (Meeting Summary)

Lab 3 uses a sample transcript stored inside the script, so it runs without any input:

```text
AI Meeting Summary
------------------
1. Meeting Summary
2. Important Decisions
3. Action Items
4. Person Responsible
```

### Example: Lab 4 (Product Description)

```text
Enter product name: TV
Enter product features: hd

AI Generated Product Description:
<product description of at most 150 words>
```

### Example: Lab 5 (Study Assistant)

```text
Enter a topic: python

AI Study Assistant
==================
1. Simple Definition
2. Easy Explanation
3. Real-Life Example
4. Important Points
5. Three Interview Questions with Answers
```

---


## Output

The screenshots below show the terminal output from each lab run. Save your own screenshots in the `outputs/` folder using the file names shown here (`lab1.png` to `lab5.png`).

### LAB 1: Customer Support Reply Generator

<img width="1920" height="1080" alt="LAB1" src="https://github.com/user-attachments/assets/4e32033b-b51c-420b-97ab-947863b49f46" />


The script asks for a customer complaint and prints the generated reply.

### LAB 2: Resume Improvement Assistant

<img width="1920" height="1080" alt="LAB2" src="https://github.com/user-attachments/assets/b464545b-c903-4162-bdca-f9b2308bc25f" />


The script asks for skills (for example `python,java,sql`) and prints a resume summary for a fresher.

### LAB 3: Meeting Summary Generator

<img width="1920" height="1080" alt="LAB3" src="https://github.com/user-attachments/assets/024c4685-81f8-4e40-9647-313fcbed574c" />

The script runs on the built-in transcript and prints the four requested sections: a meeting summary, important decisions, action items, and the person responsible for each task.

### LAB 4: Product Description Generator

<img width="1920" height="1080" alt="LAB4" src="https://github.com/user-attachments/assets/6a18d471-124d-4488-99be-9b1bd5d61808" />


The script asks for a product name and its features, then prints a description within the 150-word limit.

### LAB 5: Study Assistant

<img width="1920" height="1080" alt="LAB5" src="https://github.com/user-attachments/assets/fa346ae7-39aa-43be-9cfa-6e871498f670" />


The script asks for a topic and prints the five-part study structure.
---

## Code Explanation

This section explains every important element of the code, step by step. Start with the shared pattern, because all five labs use it.

### Shared Pattern Used in Every Lab

#### Step 1: Import the Required Modules

```python
import os
from dotenv import load_dotenv
from groq import Groq
```

| Import | What It Does | Why It Is Used |
|--------|--------------|----------------|
| `os` | Gives access to the operating system, including environment variables | To read the API key with `os.getenv()` |
| `load_dotenv` | Reads the `.env` file and loads its values as environment variables | To keep the secret key out of the source code |
| `Groq` | The client class from the Groq Python SDK | To create a client and call models hosted on Groq |

#### Step 2: Load the Environment Variables

```python
load_dotenv()
```

This reads the `.env` file in the project folder and makes `GROQ_API_KEY` available to the program. It must run before the key is read.

#### Step 3: Create the Groq Client

```python
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
```

- `os.getenv("GROQ_API_KEY")` reads the key from the environment.
- `Groq(...)` creates a client object. The client stores the authentication details and handles the communication with Groq's servers.

The client is created once at the top of each file and reused by every function. Creating it once is more efficient than creating a new connection for each request.

#### Step 4: Define a Function that Builds a Prompt

Each lab defines a function that accepts user data and returns the AI's response. The prompt is written as a multi-line f-string:

```python
prompt = f"""
You are a professional customer support executive.

Customer complaint:
{complaint}

Write a polite and professional response.
...
"""
```

- `f"""..."""` is a **triple-quoted f-string**. The triple quotes allow the prompt to span several lines, and the `f` prefix allows variables such as `{complaint}` to be inserted directly into the text.
- Each prompt has three parts: a **role** ("You are a professional customer support executive"), the **input data**, and the **requirements** (a bulleted list of rules).

Clear requirements are important because a language model has no fixed format by default. Rules such as "less than 100 words" or "4 to 5 sentences" make the output predictable and usable.

#### Step 5: Send the Request to Groq

```python
response = client.chat.completions.create(
    model="allam-2-7b",
    messages=[
        {"role": "user", "content": prompt}
    ]
)
```

| Argument | Meaning |
|----------|---------|
| `client.chat.completions` | The section of the SDK that handles chat-style requests |
| `.create()` | The method that sends the prompt and waits for the model's answer |
| `model=` | The name of the model to use. You can change this to any model available to your API key (run `groq_model.py` to list them) |
| `messages=` | A list of messages sent to the model. Each message has a `role` and the `content`. Here a single message with the role `user` carries the prompt built in Step 4 |

The `response` object contains the full result, including metadata such as token usage.

#### Step 6: Extract and Return the Text

```python
return response.choices[0].message.content
```

`response.choices` is a list of possible answers. `[0]` selects the first one, and `.message.content` is the generated text as a plain string. The function returns it so the caller can decide how to display it.

#### Step 7: Get Input and Print the Result

```python
complaint = input("Enter customer complaint: ")
reply = generate_reply(complaint)
print(reply)
```

- `input()` pauses the program, displays a message, and waits for the user to type something and press Enter. The typed text is returned as a string.
- `print()` displays text in the terminal.

Each script runs from top to bottom: it creates the client, defines the function, collects input, calls the function, and prints the output.

---

### Lab 1: AI Customer Support Reply Generator (`lab1.py`)

**Goal:** Turn a short, possibly frustrated customer complaint into a polite, professional reply.

**Function:** `generate_reply(complaint)`

| Step | Code | Explanation |
|------|------|-------------|
| 1 | `def generate_reply(complaint):` | Defines a function that accepts the complaint text as its only parameter. |
| 2 | `prompt = f"""..."""` | Assigns the role, the complaint, and the rules to a single prompt string. |
| 3 | Rules: apologize, acknowledge, offer a solution, be friendly, under 100 words | Each rule shapes the reply. The word limit keeps replies short enough for email or chat. |
| 4 | `client.chat.completions.create(...)` | Sends the prompt to the model on Groq. |
| 5 | `return response.choices[0].message.content` | Returns the generated reply. |
| 6 | `complaint = input(...)` | Collects the customer complaint from the user. |

**Why this design:** Customer support replies must be consistent in tone. Putting the tone rules in the prompt means every reply follows the same professional standard without manual editing.

---

### Lab 2: AI Resume Improvement Assistant (`lab2.py`)

**Goal:** Create a professional resume summary for a fresher based on a list of skills.

**Function:** `generate_resume_summary(skills)`

| Step | Code | Explanation |
|------|------|-------------|
| 1 | `def generate_resume_summary(skills):` | Accepts the user's skills as a string, for example `python,java,sql`. |
| 2 | `Student skills: {skills}` | Inserts the skills into the prompt. |
| 3 | `4 to 5 sentences` | Controls the length of the summary. |
| 4 | `Do not exaggerate skills` | Prevents the model from inventing experience the candidate does not have. |
| 5 | `Mention willingness to learn` | Adds a suitable tone for a candidate with limited work experience. |
| 6 | `Suitable for an IT job` | Gives the model the target industry for the vocabulary it should use. |

**Why this design:** Resumes must be honest. The "do not exaggerate" rule is an important guardrail, because language models can sometimes make achievements sound stronger than the input supports. Always review AI-generated resume content before using it.

---

### Lab 3: AI Meeting Summary Generator (`lab3.py`)

**Goal:** Read a meeting transcript and extract the summary, decisions, action items, and responsible people.

**Function:** `summarize_meeting(meeting_text)`

| Step | Code | Explanation |
|------|------|-------------|
| 1 | `meeting = """..."""` | Stores a sample transcript as a multi-line string. This version does not use `input()`. |
| 2 | `Analyze the following meeting transcript: {meeting_text}` | Inserts the transcript into the prompt. |
| 3 | Numbered list (1 to 4) | Forces the output into four fixed sections. |
| 4 | `Use simple and professional language` | Keeps the summary easy to read for busy managers. |
| 5 | `result = summarize_meeting(meeting)` | Calls the function with the transcript and stores the result. |

**Why this design:** A numbered list in the prompt produces a structured output that is easy to scan. To summarize your own meetings, replace the sample string with text typed by the user, or read it from a `.txt` file.

---

### Lab 4: AI Product Description Generator (`lab4.py`)

**Goal:** Write an e-commerce product description from a product name and a list of features.

**Function:** `generate_product_description(product_name, features)`

| Step | Code | Explanation |
|------|------|-------------|
| 1 | `def generate_product_description(product_name, features):` | Accepts two parameters, which makes the function more flexible than a single input. |
| 2 | `input("Enter product name: ")` and `input("Enter product features: ")` | Collects both values separately. |
| 3 | `Start with a short introduction` | Sets the structure of the description. |
| 4 | `Do not invent specifications` | Reduces the risk of false technical claims. |
| 5 | `Maximum 150 words` | Keeps the text suitable for product pages. |

**Why this design:** Product descriptions must be attractive but truthful. The rule "do not invent specifications" tells the model to use only the features provided.

**Limitation to be aware of:** Even with this rule, a language model may add marketing claims that were not in the input, such as lifestyle phrases or value statements. Always review generated product text before publishing it.

---

### Lab 5: AI Study Assistant (`lab5.py`)

**Goal:** Explain any college-level topic in beginner-friendly language with a fixed learning structure.

**Function:** `study_assistant(topic)`

| Step | Code | Explanation |
|------|------|-------------|
| 1 | `def study_assistant(topic):` | Accepts a topic name such as `python` or `machine learning`. |
| 2 | `You are an AI study assistant for college students.` | Sets the audience and the role. |
| 3 | Numbered structure (1 to 5) | Guarantees the same learning flow for every topic: definition, explanation, example, key points, and interview questions. |
| 4 | `Use beginner-friendly language` | Avoids unnecessary jargon. |
| 5 | `Avoid unnecessary technical complexity` | Keeps explanations focused on understanding rather than detail. |

**Why this design:** A consistent structure helps students learn in a repeatable way. The interview questions add practical value by connecting the topic to career preparation.

**Note on formatting:** The model may return Markdown symbols such as `**bold**` and `###` headings. These display correctly in Markdown viewers such as GitHub or VS Code preview, but may look raw in the terminal.

---

### Helper: Model List (`groq_model.py`)

**Goal:** Show every model ID that your Groq API key can use, so you can pick a valid value for the `model=` argument.

```python
for m in client.models.list().data:
    print(m.id)
```

| Part | Explanation |
|------|-------------|
| `client.models.list()` | Asks the Groq API for the list of available models. |
| `.data` | The list of model objects inside the response. |
| `m.id` | The model name, which is the exact string to pass to `model=` in the labs. |

**Why it is useful:** Models on Groq are added, updated, and retired over time. If a lab fails because the model is not found, run this script and replace `allam-2-7b` with an ID from the list.

---


---

## Troubleshooting

| Problem | Likely Cause | Solution |
|---------|--------------|----------|
| `GROQ_API_KEY` is `None` or an authentication error (401) appears | The `.env` file is missing, misnamed, or in the wrong folder, or the key is invalid | Make sure the file is named exactly `.env` and is in the project root. Check that the line reads `GROQ_API_KEY=your_key` with no quotes. If the key is still rejected, create a new one in the [Groq Console](https://console.groq.com/keys). |
| An error says the model does not exist or you do not have access to it | The model name is retired or not available for your API key | Run `python groq_model.py` to list the available models, or check the [Groq models documentation](https://console.groq.com/docs/models), then update the `model=` argument in the script. |
| A rate limit error (429) appears | Too many requests or tokens in a short time on your plan | Wait a short while and run the script again. Check your limits in the [Groq Console](https://console.groq.com/). |
| `ModuleNotFoundError: No module named 'groq'` | Dependencies are not installed in the active environment | Activate your environment and run `pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'dotenv'` | `python-dotenv` is not installed | Run `pip install python-dotenv`, or reinstall from `requirements.txt`. |
| PowerShell says scripts are disabled | Windows execution policy blocks activation scripts | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate the environment again. |
| Output is in the wrong language or format | The prompt rules are too loose | Make the requirements in the prompt more specific. |

---

## Security Notes

- **Never commit your API key.** Add `.env` to `.gitignore` before pushing to GitHub.
- **Revoke any exposed key immediately.** You can delete or regenerate keys in the [Groq Console](https://console.groq.com/keys).
- **Review AI output before use.** Generated replies, summaries, and descriptions can contain errors or invented details.

Recommended `.gitignore` content:

```gitignore
.env
venv/
__pycache__/
```

---

## Roadmap

- Add `try` and `except` error handling around API calls
- Move all prompts into a separate module for easier editing
- Read meeting transcripts from `.txt` files
- Build a web interface with Streamlit or Flask
- Add a menu that lets the user choose any of the five labs
- Add automated tests for the prompt-building functions
- Add a `temperature` setting to control how creative the output is

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Acknowledgments

- [Groq](https://groq.com/) for the fast inference API
- [Groq Python SDK](https://github.com/groq/groq-python) for the client library
- [python-dotenv](https://pypi.org/project/python-dotenv/) for environment variable management
- [Shields.io](https://shields.io/) for the README badges
