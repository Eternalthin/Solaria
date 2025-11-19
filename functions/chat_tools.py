from .config import client, messages

def chat_qwen(user_input):
    messages.append({"role": "user", "content": user_input})
    completion = client.chat.completions.create(
        model="qwen/qwen3-next-80b-a3b-instruct",
        messages=messages,
        temperature=0.6,
        top_p=0.7,
        max_tokens=4096,
        stream=True
    )

    print("Asistente: ", end="", flush=True)
    full_response = ""
    for chunk in completion:
        if chunk.choices[0].delta.content:
            text = chunk.choices[0].delta.content
            print(text, end="", flush=True)
            full_response += text
    print("\n")

    messages.append({"role": "assistant", "content": full_response})
