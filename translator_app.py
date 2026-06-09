import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
import pygame
import os

# Initialize Pygame mixer for audio playback
pygame.mixer.init()

# Dictionary of commonly used languages and their codes
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Japanese": "ja",
    "Portuguese": "pt"
}

def translate_text():
    """Handles the translation logic."""
    source_lang_name = src_lang_combo.get()
    target_lang_name = dest_lang_combo.get()
    text_to_translate = input_text.get("1.0", tk.END).strip()

    if not text_to_translate:
        messagebox.showwarning("Warning", "Please enter some text to translate.")
        return

    try:
        # Get language codes from the dictionary
        src_code = LANGUAGES[source_lang_name]
        dest_code = LANGUAGES[target_lang_name]

        # Perform translation using Google Translate API via deep-translator
        translated = GoogleTranslator(source=src_code, target=dest_code).translate(text_to_translate)
        
        # Clear output box and insert translated text
        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state=tk.DISABLED)
        
    except Exception as e:
        messagebox.showerror("Translation Error", f"An error occurred: {str(e)}")

def copy_to_clipboard():
    """Copies the translated text to the clipboard."""
    translated_content = output_text.get("1.0", tk.END).strip()
    if translated_content:
        window.clipboard_clear()
        window.clipboard_append(translated_content)
        window.update()  # Keeps the clipboard content active
        messagebox.showinfo("Success", "Translated text copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Nothing to copy.")

def text_to_speech():
    """Converts the translated text into speech."""
    translated_content = output_text.get("1.0", tk.END).strip()
    target_lang_name = dest_lang_combo.get()
    
    if not translated_content:
        messagebox.showwarning("Warning", "No translated text to speak.")
        return

    try:
        dest_code = LANGUAGES[target_lang_name]
        
        # Stop any playing audio before playing a new one
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        
        # Generate speech
        tts = gTTS(text=translated_content, lang=dest_code, slow=False)
        filename = "temp_translation.mp3"
        tts.save(filename)
        
        # Play speech using pygame
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        
    except Exception as e:
        messagebox.showerror("TTS Error", f"Could not generate speech: {str(e)}")

# --- GUI Layout Setup ---
window = tk.Tk()
window.title("CodeAlpha - Language Translation Tool")
window.geometry("650x550")
window.configure(bg="#f4f6f9")

# Custom Styling
style = ttk.Style()
style.theme_use('clam')

# Title Banner
title_label = tk.Label(window, text="🌐 AI Language Translator", font=("Helvetica", 18, "bold"), bg="#1e293b", fg="white", pady=10)
title_label.pack(fill=tk.X)

# Main Container Frame
main_frame = tk.Frame(window, bg="#f4f6f9", padx=20, pady=15)
main_frame.pack(fill=tk.BOTH, expand=True)

# Language Selection Row
lang_frame = tk.Frame(main_frame, bg="#f4f6f9")
lang_frame.pack(fill=tk.X, pady=5)

tk.Label(lang_frame, text="Source Language:", font=("Helvetica", 10, "bold"), bg="#f4f6f9").grid(row=0, column=0, sticky="w", padx=5)
src_lang_combo = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys()), width=20, state="readonly")
src_lang_combo.grid(row=0, column=1, padx=5)
src_lang_combo.set("English")

tk.Label(lang_frame, text="Target Language:", font=("Helvetica", 10, "bold"), bg="#f4f6f9").grid(row=0, column=2, sticky="w", padx=25)
dest_lang_combo = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys()), width=20, state="readonly")
dest_lang_combo.grid(row=0, column=3, padx=5)
dest_lang_combo.set("Spanish")

# Input Text Area
tk.Label(main_frame, text="Enter Text:", font=("Helvetica", 11, "bold"), bg="#f4f6f9").pack(anchor="w", pady=(10, 2))
input_text = tk.Text(main_frame, height=6, font=("Helvetica", 11), wrap=tk.WORD, bd=1, relief=tk.SOLID)
input_text.pack(fill=tk.X, pady=5)

# Translate Action Button
translate_btn = tk.Button(main_frame, text="Translate Text", font=("Helvetica", 12, "bold"), bg="#2563eb", fg="white", activebackground="#1d4ed8", activeforeground="white", cursor="hand2", command=translate_text)
translate_btn.pack(fill=tk.X, pady=15)

# Output Text Area
tk.Label(main_frame, text="Translation:", font=("Helvetica", 11, "bold"), bg="#f4f6f9").pack(anchor="w", pady=(5, 2))
output_text = tk.Text(main_frame, height=6, font=("Helvetica", 11), wrap=tk.WORD, bd=1, relief=tk.SOLID, bg="#e2e8f0", state=tk.DISABLED)
output_text.pack(fill=tk.X, pady=5)

# Extra Features Utility Button Row
button_frame = tk.Frame(main_frame, bg="#f4f6f9")
button_frame.pack(pady=15)

copy_btn = tk.Button(button_frame, text="📋 Copy Translation", font=("Helvetica", 10, "bold"), bg="#10b981", fg="white", activebackground="#059669", activeforeground="white", cursor="hand2", padx=15, command=copy_to_clipboard)
copy_btn.grid(row=0, column=0, padx=10)

listen_btn = tk.Button(button_frame, text="🔊 Listen / TTS", font=("Helvetica", 10, "bold"), bg="#8b5cf6", fg="white", activebackground="#7c3aed", activeforeground="white", cursor="hand2", padx=15, command=text_to_speech)
listen_btn.grid(row=0, column=1, padx=10)

# Clean up audio file upon closing the window
def on_closing():
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    if os.path.exists("temp_translation.mp3"):
        try:
            os.remove("temp_translation.mp3")
        except OSError:
            pass
    window.destroy()

window.protocol("WM_DELETE_WINDOW", on_closing)

# Start the application loop
window.mainloop()