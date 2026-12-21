# 🍳 Healthy Breakfast Ideas Generator using LangChain

## 📌 Project Overview

This project uses **LangChain and OpenAI's GPT-4o-mini model** to generate five healthy breakfast ideas based on a predefined prompt.

It demonstrates how to connect an LLM using LangChain, send prompts, retrieve responses, and experiment with model temperature.

## 🎯 Objectives

- Understand how LangChain connects with an LLM.
- Use `ChatOpenAI` to invoke the language model.
- Generate exactly five healthy breakfast ideas.
- Understand the difference between `reply` and `reply.content`.
- Experiment with temperature and response consistency.
- Manage API keys securely using environment variables.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain OpenAI
- OpenAI GPT-4o-mini
- python-dotenv

## 📂 Project Structure

```text
Breakfast app/
│
├── breakfast.py
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project folder

```bash
cd "Breakfast app"
```

### 3. Install dependencies

```bash
pip install -r ..\requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project folder:

```env
OPENAI_API_KEY=your_openai_api_key
```

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Run the application

```bash
python breakfast.py
```

## 💻 Implementation

The application follows five main steps:

1. Load environment variables using `load_dotenv()`.
2. Initialize the model using `ChatOpenAI`.
3. Define a prompt requesting exactly five healthy breakfast ideas.
4. Invoke the model using `llm.invoke(prompt)`.
5. Print only the generated text using `reply.content`.

### Model Configuration

```python
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)
```

## 🧪 Experiment: Temperature and Consistency

The application was executed multiple times using the same prompt.

**Observations:**

- With the default temperature, some runs produced identical responses while another produced different ideas.
- With `temperature=0`, some breakfast ideas remained the same, but the complete responses were still different.
- Temperature 0 encourages more predictable responses but does not guarantee identical output every time.

## 📚 Key Learnings

- How to initialize an LLM using LangChain.
- How `invoke()` works and returns an AI message object.
- Why `reply.content` is used to extract the actual response.
- How prompt instructions influence LLM responses.
- How temperature influences response variability.
- How to securely manage API keys using `.env`.

## 🚀 Future Improvements

- Allow users to enter their own dietary preferences.
- Generate breakfast ideas based on available ingredients.
- Add a simple Streamlit user interface.
- Save generated breakfast ideas to a file.
