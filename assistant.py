import os
from openai import OpenAI

# 🔑 OpenRouter / DeepSeek free API key
API_KEY = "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"  # replace with your key

client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

# ---------------------------
# 📂 Load all project files
# ---------------------------
def load_project(base_path=".", extensions=(".py", ".js", ".ts", ".html", ".css", ".md")):
    project_files = {}
    for root, _, files in os.walk(base_path):
        for file in files:
            if file.endswith(extensions):
                path = os.path.join(root, file)
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        project_files[path] = f.read()
                except Exception as e:
                    print(f"⚠️ Could not read {path}: {e}")
    return project_files

# ---------------------------
# 📝 Chunk files to fit API limits
# ---------------------------
def chunk_text(text, max_length=1500):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + max_length])
        start += max_length
    return chunks

# ---------------------------
# 💬 Ask AI
# ---------------------------
def ask_ai(question, project_files):
    # Build context using chunks
    context_chunks = []
    for path, content in project_files.items():
        for chunk in chunk_text(content):
            context_chunks.append(f"File: {path}\n{chunk}")

    # Combine chunks with question, limit to first 10 chunks for free API
    context = "\n\n".join(context_chunks[:10])

    prompt = f"""
You are a coding assistant like Cursor. The user has a project with the following code:

{context}

Answer the user's question in a friendly, helpful way.

User: {question}
AI:
"""
    response = client.chat.completions.create(
        model="deepseek/deepseek-r1:free",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]

# ---------------------------
# 🤖 Chat loop
# ---------------------------
def chat():
    project_files = load_project(".")
    print(f"🤖 Project loaded with {len(project_files)} files (chunked for free API).")
    print("Chatbot ready! Type 'exit' to quit.\n")

    while True:
        query = input("You: ")
        if query.lower() == "exit":
            print("👋 Goodbye!")
            break

        answer = ask_ai(query, project_files)
        print(f"\nAI: {answer}\n")

if __name__ == "__main__":
    chat()
