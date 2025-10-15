from openai import OpenAI
import os

# Create a client that connects using your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Send a simple request to the model
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Hello from Floyd in Salt Lake City! How are you?"}
    ]
)

# Print what the AI responded
print(response.choices[0].message.content)

