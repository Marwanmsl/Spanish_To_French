import tkinter as tk
from tkinter import scrolledtext
from google import genai
import re

# Initialize the Gemini client
client = genai.Client(api_key="AIzaSyBnINgOyZ76UPZq3NrTpOQmVA1tSufiI94")

def clean_text(text):
    """Removes *, markdown symbols, and extra spaces from AI output."""
    # Remove markdown-style bullets and stars
    text = re.sub(r"\*", "", text)
    # Remove excessive spaces
    text = re.sub(r"\s+", " ", text)
    # Add line breaks after punctuation for readability
    text = re.sub(r"([.!?])\s+", r"\1\n", text)
    return text.strip()

# AI chatbot response function
def translate_chatbot(user_input):
    prompt = f"""
    The user will speak in Spanish.
    Understand their meaning and reply naturally in French.
    Avoid using asterisks (*) or markdown formatting in your reply.

    User: {user_input}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Clean and return formatted response
    return clean_text(response.text.strip())

# Function to handle send button
def send_message():
    user_input = entry.get().strip()
    if not user_input:
        return

    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, f"👤 (ES): {user_input}\n", "user")
    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)

    entry.delete(0, tk.END)
    root.update()

    # Get chatbot response
    reply = translate_chatbot(user_input)
    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, f"🤖 (FR): {reply}\n\n", "bot")
    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)

# ---------- UI Setup ----------
root = tk.Tk()
root.title("AI Chatbot (Spanish → French)")
root.geometry("550x650")
root.configure(bg="#f4f4f9")

# Chat display
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12), bg="#ffffff")
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_window.config(state=tk.DISABLED)

# Style
chat_window.tag_config("user", foreground="#1a73e8")
chat_window.tag_config("bot", foreground="#34a853")

# Input area
entry_frame = tk.Frame(root, bg="#f4f4f9")
entry_frame.pack(padx=10, pady=10, fill=tk.X)

entry = tk.Entry(entry_frame, font=("Arial", 14))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

send_btn = tk.Button(entry_frame, text="Send", font=("Arial", 12, "bold"), bg="#1a73e8", fg="white", command=send_message)
send_btn.pack(side=tk.RIGHT)

root.mainloop()
