

from openai import OpenAI

client = OpenAI(api_key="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")

prompt = "Write a short paragraph about artificial intelligence."

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    max_output_tokens=100
)

print(response.output[0].content[0].text)
