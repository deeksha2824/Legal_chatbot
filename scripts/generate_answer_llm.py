from dotenv import load_dotenv
import os
import openai
import json

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found! Check your .env file.")

client = openai.OpenAI(api_key=api_key)

def generate_answer(question, retrieved_chunks):
    context = "\n\n".join([f"{c['section_heading']}: {c['text']}" for c in retrieved_chunks])
    prompt = f"""You are a legal assistant. Answer the question with relevant law citations. \
If the answer is not found, say 'I don’t know.'
Sections:
{context}
Question: {question}
Always cite the section heading in your answer.
"""
    res = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=400
    )
    return res.choices[0].message.content.strip()

if __name__ == "__main__":
    # Example manual test
    example_chunks = [
        {"section_heading": "Section 378", "text": "Theft definition..."},
        {"section_heading": "Section 379", "text": "Punishment for theft is imprisonment up to 3 years."}
    ]
    q = input("Type your legal question: ")
    answer = generate_answer(q, example_chunks)
    print("\nAnswer:\n", answer)
