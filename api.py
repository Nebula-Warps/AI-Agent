from openai import OpenAI

client = OpenAI(api_key="My_API_Key", base_url="https://openrouter.ai/api/v1")

messages = []

while True:
    user = input("User: ")
    messages.append({"role": "user", "content": user})
    if user.strip().lower() in ("exit", "quit"):
        break

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print(f"Agent: {reply}")