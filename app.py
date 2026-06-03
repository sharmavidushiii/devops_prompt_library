from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

prompt = """
You are a DevOps Engineer.
Analyze the input and provide:
1. Issue
2. Severity
3. Recommendation
"""

user_input = input("Enter logs/code: ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": prompt},
        {"role": "user", "content": user_input}
    ]
)

print("\nAnalysis:")
print(response.choices[0].message.content)