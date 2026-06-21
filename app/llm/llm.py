from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()



llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

def generate_ans(question, docs):
    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
You are a helpful assistant.

Context:
{context}

Question:
{question}

Answer only from the context.
If answer is unavailable say:
'I could not find this information.'
"""

    response = llm.invoke(prompt)

    return response.content