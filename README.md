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
```

---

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
