# Real-Time-Emotion-Detection-System
😃 Real-Time Emotion Detection System
Python | OpenCV | DeepFace | Tkinter GUI | Text-to-Speech

This project is a real-time human emotion detection application built using DeepFace for emotion recognition, OpenCV for video capture, and a Tkinter GUI for live monitoring.
It displays live camera feed, shows detected emotions, logs them into a CSV file, and provides optional text-to-speech (TTS) feedback.

🚀 Features
🎥 Real-Time Emotion Detection

Captures live video using OpenCV

Detects face and analyzes emotion with DeepFace

Shows detected emotion instantly

🖥️ Tkinter-based GUI

Live camera feed

Real-time emotion display

Scrollable log viewer

Start/Stop buttons

🗂️ Emotion Logging

Automatically logs timestamp + emotion to emotion_log.csv

Useful for behavioral research, analytics, mental-health apps

🔊 Text-to-Speech Feedback (Async)

Speaks motivating lines based on detected emotion

Uses threaded speech engine so the UI never freezes

📈 Emotion Trend Visualization (Optional)

Matplotlib line graph for emotion trends

Helps understand emotional changes over time

🧠 Tech Stack
Component	Technology
Emotion Recognition	DeepFace
Face Detection	OpenCV
GUI	Tkinter
Speech Output	Pyttsx3
Data Logging	CSV
Plotting	Matplotlib


▶️ Running the Project
1. Install Required Libraries
pip install deepface opencv-python pyttsx3 matplotlib pandas

2. Run the Application
python app.py

🧾 Output Example (CSV Log)
timestamp,emotion
2025-04-17 10:33:27,Happy
2025-04-17 10:33:28,Neutral

🖼️ GUI Preview (Features)

Live webcam stream

Detected emotion label

Textbox with scrolling logs

Buttons: Start Detection, Stop, Show Graph

🔧 Customization
Change Motivational Responses

Edit in:

tts_engine.py

Change Camera Source

In detector.py:

cv2.VideoCapture(0)

Add More Emotions

DeepFace supports:

happy

sad

angry

surprise

fear

neutral

disgust

🛠️ Future Enhancements

Emotion-based music or activities

Speech-to-emotion sentiment analysis

Multi-person emotion detection

Save video snapshots on emotion change

👨‍💻 Author

Gulam Hasan
Computer Vision Enthusiast | Python Developer | AI & ML
