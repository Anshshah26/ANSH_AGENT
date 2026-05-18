<<<<<<< HEAD
# LangChain + Groq API Agent Project

This project demonstrates a Python AI Agent using LangChain and the Groq API (running `llama3-70b-8192`). The agent uses a `ZERO_SHOT_REACT_DESCRIPTION` setup with two tools:
1. **Calculator Tool** (via LangChain's `llm-math`)
2. **Custom Lookup Tool** (Querying a mock in-memory user dictionary)

## Prerequisites
- Python 3.8+ installed on your machine.
- A free API Key from [Groq Console](https://console.groq.com/keys).

## Setup Instructions

### 1. Create a Virtual Environment
Open your terminal (PowerShell or Command Prompt) in this project directory and run:
```bash
python -m venv venv
```

### 2. Activate the Virtual Environment
- **Windows (PowerShell):**
  ```bash
  .\venv\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt):**
  ```bash
  .\venv\Scripts\activate.bat
  ```

### 3. Install Dependencies
Ensure your virtual environment is activated, then install the required packages:
```bash
pip install -r requirements.txt
```

### 4. Setup Groq API Key
1. Open the `.env` file in the project folder.
2. Replace `your_api_key_here` with your actual Groq API key.

### 5. Run the Project
Execute the main script to see the agent in action:
```bash
python main.py
=======
# ANSH_AGENT 🤖

AI-powered agent projects built using LangChain, Groq, Gemini, and Python.

## 🚀 Features

* AI Email Generator
* LinkedIn Post Generator
* Cricket Commentary Generator
* Prompt Engineering with LangChain
* Groq & Gemini LLM Integration
* Environment Variable Security with `.env`

---

# 🛠️ Tech Stack

* Python
* LangChain
* Groq API
* Google Gemini API
* dotenv

---

# 📂 Project Structure

```bash
ANSH_AGENT/
│
├── cricket.py
├── emailwithtogehter.py
├── linkdin.py
├── .gitignore
└── README.md
>>>>>>> 572d6fe059e8a3c2c661c49adc8f22598c6550b2
```

---

<<<<<<< HEAD
## Sample Terminal Output
```
Initializing Groq LLM...
Setting up tools...
Initializing Agent with ZERO_SHOT_REACT_DESCRIPTION...

--- Starting Query Execution ---

> Query: What is 347 * 892?


> Entering new AgentExecutor chain...
I need to calculate the product of 347 and 892.
Action: Calculator
Action Input: 347 * 892
Observation: Answer: 309524
Thought:I have the answer to the multiplication.
Final Answer: 309524

> Finished chain.

Final Answer: 309524

--------------------------------------------------

> Query: Look up user ID 42


> Entering new AgentExecutor chain...
I need to look up the user details for user ID 42.
Action: User_Lookup
Action Input: 42
Observation: User Details for ID 42: {'name': 'Alice Smith', 'role': 'Admin', 'department': 'IT'}
Thought:I have the user details for user ID 42.
Final Answer: The user details for user ID 42 are: Name - Alice Smith, Role - Admin, Department - IT.

> Finished chain.

Final Answer: The user details for user ID 42 are: Name - Alice Smith, Role - Admin, Department - IT.

--------------------------------------------------
```
=======
# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Anshshah26/ANSH_AGENT.git
```

Move into the project folder:

```bash
cd ANSH_AGENT
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
```

---

# ▶️ Run The Project

## Cricket Commentary AI

```bash
python cricket.py
```

## LinkedIn Post Generator

```bash
python linkdin.py
```

## Email Generator

```bash
python emailwithtogehter.py
```

---

# 📸 Sample Use Cases

* Generate live cricket commentary
* Create engaging LinkedIn posts
* Generate professional emails
* Learn LangChain prompt engineering

---

# 📌 Future Improvements

* Streamlit UI
* AI Agents with Tools
* Multi-model support
* Memory integration
* Deployment support

---

# 👨‍💻 Author
>>>>>>> 572d6fe059e8a3c2c661c49adc8f22598c6550b2
