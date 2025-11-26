import cv2
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext
from PIL import Image, ImageTk
from deepface import DeepFace
import pyttsx3
from datetime import datetime
import csv
import os
from queue import Queue
import time

# ========== TTS ==========
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
speak_queue = Queue()

def speaker_worker():
    while True:
        msg = speak_queue.get()
        if msg:
            engine.say(msg)
            engine.runAndWait()
        speak_queue.task_done()

threading.Thread(target=speaker_worker, daemon=True).start()

def speak_emotion(emotion):
    text = {
        "happy": "You look happy! Keep smiling!",
        "sad": "You look a bit sad. Breathe and smile.",
        "neutral": "You look calm and composed.",
        "angry": "Try to stay calm. You're doing great!"
    }.get(emotion, f"You seem {emotion} today.")
    speak_queue.put(text)

# ========== Logging ==========
log_file = "emotion_log.csv"
if not os.path.exists(log_file):
    with open(log_file, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Emotion"])

def log_emotion(emotion):
    with open(log_file, "a", newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%H:%M:%S"), emotion])

# ========== GUI ==========
class EmotionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Real-Time Emotion Detector")
        self.cap = cv2.VideoCapture(0)
        self.running = False
        self.emotion_text = "Detecting..."

        # Setup GUI Layout
        self.video_label = tk.Label(root)
        self.video_label.pack()

        self.emotion_label = tk.Label(root, text="😐 Detecting...", font=("Arial", 20))
        self.emotion_label.pack(pady=5)

        self.toggle_btn = tk.Button(root, text="Start Detection", command=self.toggle_detection, bg="green", fg="white")
        self.toggle_btn.pack(pady=10)

        self.log_text = scrolledtext.ScrolledText(root, height=10, width=50)
        self.log_text.pack(pady=10)

        self.update_frame()

    def toggle_detection(self):
        self.running = not self.running
        self.toggle_btn.config(text="Stop Detection" if self.running else "Start Detection",
                               bg="red" if self.running else "green")

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        if self.running:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml') \
                .detectMultiScale(gray, 1.1, 5)

            if len(faces) > 0:
                x, y, w, h = faces[0]
                face_roi = frame[y:y+h, x:x+w]
                try:
                    result = DeepFace.analyze(face_roi, actions=['emotion'], enforce_detection=False)
                    emotion = result[0]['dominant_emotion']

                    if emotion != self.emotion_text:
                        self.emotion_text = emotion
                        speak_emotion(emotion)
                        log_emotion(emotion)
                        self.update_log(emotion)

                except Exception as e:
                    print("Emotion analysis error:", e)

        # Draw UI frame
        emoji = {
            "happy": "😄", "sad": "😢", "neutral": "😐",
            "angry": "😠", "surprise": "😲", "fear": "😨", "disgust": "😒"
        }.get(self.emotion_text, "😶")

        self.emotion_label.config(text=f"{emoji} {self.emotion_text}")

        # Convert for Tkinter
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        imgtk = ImageTk.PhotoImage(image=img)
        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)

        self.root.after(100, self.update_frame)

    def update_log(self, emotion):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {emotion}\n")
        self.log_text.see(tk.END)

# ========== Launch ==========
root = tk.Tk()
app = EmotionApp(root)
root.mainloop()
