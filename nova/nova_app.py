import tkinter as tk
from tkinter import scrolledtext, messagebox
from voice.stt import record_audio, transcribe
from voice.tts import speak
from assistant.brain import chat_with_gpt
from assistant.commands import execute_command
import threading

class NOVAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NOVA - Desktop Assistant")
        self.root.geometry("700x400")
        self.root.configure(bg="#2b2b2b")
        
        # Title
        title = tk.Label(
            root, 
            text="🎧 NOVA Assistant", 
            font=("Segoe UI", 16, "bold"),
            bg="#2b2b2b",
            fg="#ffffff"
        )
        title.pack(pady=10)
        
        # Output text area
        self.output_text = scrolledtext.ScrolledText(
            root,
            height=12,
            width=80,
            bg="#1e1e1e",
            fg="#00ff00",
            font=("Courier", 10),
            state=tk.DISABLED
        )
        self.output_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = tk.Frame(root, bg="#2b2b2b")
        button_frame.pack(pady=10)
        
        # Speak button
        self.speak_button = tk.Button(
            button_frame,
            text="🎙️ Speak",
            command=self.on_speak,
            font=("Segoe UI", 12),
            bg="#0078d4",
            fg="white",
            padx=20,
            pady=10
        )
        self.speak_button.pack(side=tk.LEFT, padx=5)
        
        # Exit button
        self.exit_button = tk.Button(
            button_frame,
            text="Exit",
            command=self.on_exit,
            font=("Segoe UI", 12),
            bg="#d83b01",
            fg="white",
            padx=20,
            pady=10
        )
        self.exit_button.pack(side=tk.LEFT, padx=5)
    
    def log(self, text):
        """Add text to the output area"""
        self.output_text.config(state=tk.NORMAL)
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)
        self.output_text.config(state=tk.DISABLED)
    
    def handle_voice(self):
        """Handle voice input in a separate thread"""
        try:
            self.log("🎤 Listening...")
            self.speak_button.config(state=tk.DISABLED)
            
            audio = record_audio()
            self.log("🔄 Transcribing...")
            user_text = transcribe(audio)
            self.log(f"You: {user_text}")
            
            cmd_response = execute_command(user_text)
            if cmd_response:
                reply = cmd_response
            else:
                self.log("🤖 Thinking...")
                reply = chat_with_gpt(user_text)
            
            self.log(f"NOVA: {reply}")
            self.log("🔊 Speaking...")
            speak(reply)
            self.log("✓ Done!\n")
        except Exception as e:
            self.log(f"❌ Error: {str(e)}\n")
        finally:
            self.speak_button.config(state=tk.NORMAL)
    
    def on_speak(self):
        """Handle speak button click"""
        threading.Thread(target=self.handle_voice, daemon=True).start()
    
    def on_exit(self):
        """Handle exit button click"""
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = NOVAApp(root)
    root.mainloop()
