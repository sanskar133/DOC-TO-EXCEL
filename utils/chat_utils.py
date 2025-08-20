import tempfile
import PyPDF2
import os
from typing import List, Dict
import tiktoken
from openai import OpenAI
from prompt import chat_prompt_template
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chunk_uploded_file(uploaded_file):
    documents =[]
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(uploaded_file.getvalue())
        temp_path = temp_file.name

    try:
        reader = PyPDF2.PdfReader(temp_path)
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():  # Only add non-empty pages
                doc = {
                    "page_content" : text,
                    "metadata" : {"source": uploaded_file.name, "page": i + 1},
                }
                documents.append(doc)
    finally:
        os.unlink(temp_path)

    return documents



def chunk_text_with_tiktoken(
    documents: List[Dict], chunk_size: int = 500, overlap: int = 50
) -> List[Dict]:
    chunked_docs = []
    # Initialize tokenizer
    enc = tiktoken.get_encoding("cl100k_base")  # GPT-4 tokenizer

    for doc in documents:
        content = doc["page_content"]
        tokens = enc.encode(content)

        # Create chunks based on token counts
        for i in range(0, len(tokens), chunk_size - overlap):
            chunk_tokens = tokens[i : i + chunk_size]
            chunk_text = enc.decode(chunk_tokens)

            if len(chunk_text.strip()) > 0:
                chunk_doc = {
                    "page_content" :chunk_text,
                    "metadata" :{
                        "source": doc["metadata"]["source"],
                        "page": doc["metadata"]["page"],
                        "chunk": i // (chunk_size - overlap),
                    },
                }
                chunked_docs.append(chunk_doc)

    return chunked_docs


def get_embeddings(
    texts: List[Dict], model: str = "text-embedding-3-small"
) -> List[List[float]]:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    embeddings = []
    batch_size = 100  

    for i in range(0, len(texts), batch_size):
        batch_texts = [t["page_content"] for t in texts[i : i + batch_size]]
        response = client.embeddings.create(input=batch_texts, model=model)
        batch_embeddings = [item.embedding for item in response.data]
        embeddings.extend(batch_embeddings)

    return embeddings

def store_in_db(embeddings : List[List[float]], chunks: List[Dict]):
    "Store Embeddings and Chunks in DB"



def get_question_embedding(user_question: str, model: str = "text-embedding-3-small") -> List[float]:

    #client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.embeddings.create(input=[user_question], model=model)
    return response.data[0].embedding

def get_relevant_chunks(query_embedding):

    '''return relevant chunks based on the user query embedding'''

    rel_chunks = []
    return rel_chunks

def get_final_prompt(user_question: str, relevant_chunks: List[Dict], chat_history: List[Dict], prompt_template:str):

    formatted_prompt = prompt_template.format(context= relevant_chunks, history_text = chat_history, user_question = user_question)

    return formatted_prompt

def append_qa_to_history(user_question, llm_response, chat_history):

    #after appending we clean the user_question in session state

    chat_history.append({"role" : "user", "content": user_question})

    chat_history.append({"role" : "assistant", "content": llm_response})



def get_llm_response(user_question: str, relevant_chunks, chat_history) -> str:

    #client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    formatted_prompt = get_final_prompt(
        user_question=user_question, 
        relevant_chunks=relevant_chunks, 
        chat_history=chat_history, 
        prompt_template=chat_prompt_template
    )

    system_message = {
        "role": "system",
        "content": "You are a helpful assistant answering questions based on the provided context..."
    }

    
    user_message = {"role": "user", "content": formatted_prompt}
    
    messages = [system_message, user_message]  

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0,
        top_p= 0,
        max_tokens=2048,
    )

    return response.choices[0].message.content

def delete_from_db():
    pass