
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 1. Load environment variables
load_dotenv()

# 2. Initialize the language model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# 3. Define the prompt
prompt = """
Suggest exactly 5 healthy breakfast ideas.

Requirements:
- Include nutritious ingredients.
- Prefer balanced meals with protein and fiber.
- Number the ideas from 1 to 5.
- Write one idea per line.
- Do not include any introduction or conclusion.
"""

# 4. Send the prompt to the model
reply = llm.invoke(prompt)

# 5. Print only the response text
print(reply.content)
