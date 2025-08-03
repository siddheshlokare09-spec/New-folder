from groq import Groq


client = Groq(api_key="YOUR API KEY")  # Replace with your actual key


conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful assistant that answer ONLY questions related to EXTC NOTES . if the user ask anything out of this topic refuse them and guide them back to the topic. "
    }
]

while True:
    user_input = input("You: ")
    if user_input.lower() == 'bye':
        print("Bot: Goodbye!")
        break

    
    conversation_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )

    reply = response.choices[0].message.content
    print("Bot:", reply)

    conversation_history.append({"role": "assistant", "content": reply})