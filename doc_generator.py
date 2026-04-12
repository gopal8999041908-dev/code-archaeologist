import os
from groq import Groq

# Create a connection to Groq AI using your API key
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def generate_docs(function_name, source_code):
    # Ask Groq AI to write documentation for this function
    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"Write clean Markdown documentation for this Python function called '{function_name}':\n\n{source_code}"
            }
        ]
    )
    # Get the response text from AI
    return chat.choices[0].message.content

def save_docs(filename, content):
    # Create a /docs folder if it doesn't exist
    os.makedirs("docs", exist_ok=True)
    
    # Save the documentation as a .md file
    output_path = os.path.join("docs", filename + ".md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved docs for: {filename}")

# This runs only when you start this file directly
if __name__ == "__main__":
    # Test it with a simple example function
    test_code = "def add(a, b):\n    return a + b"
    docs = generate_docs("add", test_code)
    save_docs("add", docs)
    print("\n--- GENERATED DOCS ---")
    print(docs)