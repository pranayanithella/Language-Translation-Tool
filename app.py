import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip
from gtts import gTTS
from playsound import playsound
import os

# Supported Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko"
}

# Translation Function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showerror("Error", "Please enter some text")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Copy Function
def copy_text():
    pyperclip.copy(output_text.get("1.0", tk.END))
    messagebox.showinfo("Copied", "Translated text copied!")

# Speak Function
def speak_text():
    text = output_text.get("1.0", tk.END).strip()

    if text == "":
        return

    language = languages[target_lang.get()]

    tts = gTTS(text=text, lang=language)

    filename = "voice.mp3"

    tts.save(filename)

    playsound(filename)

    os.remove(filename)

# Main Window
root = tk.Tk()

root.title("Language Translation Tool")

root.geometry("700x600")

root.resizable(False, False)

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial",20,"bold")
)

title.pack(pady=10)

source_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly"
)

source_lang.current(0)

source_lang.pack(pady=5)

target_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly"
)

target_lang.current(2)

target_lang.pack(pady=5)

input_label = tk.Label(root,text="Enter Text")

input_label.pack()

input_text = tk.Text(root,height=8,width=70)

input_text.pack()

translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white"
)

translate_btn.pack(pady=10)

output_label = tk.Label(root,text="Translated Text")

output_label.pack()

output_text = tk.Text(root,height=8,width=70)

output_text.pack()

copy_btn = tk.Button(
    root,
    text="Copy",
    command=copy_text,
    bg="blue",
    fg="white"
)

copy_btn.pack(pady=5)

speak_btn = tk.Button(
    root,
    text="Speak",
    command=speak_text,
    bg="orange",
    fg="white"
)

speak_btn.pack(pady=5)

root.mainloop()