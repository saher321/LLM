from ollama import chat
from knowledge_base import COMPANY_KNOWLEDGE

SYSTEM_PROMPT = f"""
You are a professional AI assistant.

Use the following company information to answer questions.

{COMPANY_KNOWLEDGE}
"""

print("=== PNY AI Assistant ===")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print(f"\nBot: {response['message']['content']}\n")