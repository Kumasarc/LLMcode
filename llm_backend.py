import ollama

def chat_with_llama(messages, model="llama3.1"):
    response = ollama.chat(
        model=model,
        messages=messages
    )
    return response["message"]["content"]
