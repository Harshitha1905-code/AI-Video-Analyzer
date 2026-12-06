# 🎥 AI Video Analyzer

## 📌 Project Overview

AI Video Analyzer is a Python-based application that analyzes uploaded videos using Artificial Intelligence. It extracts important frames, generates visual descriptions, converts speech into text, and creates an overall video summary.

The application provides a simple and user-friendly interface built using Streamlit.

## ✨ Features

- 📹 Upload and preview video files.
- 🎞️ Extract important frames from videos.
- 🤖 Analyze video frames using AI.
- 📝 Generate automatic video summaries.
- 🎤 Convert video speech into text.
- 📊 Display analysis progress.
- 📥 Download the complete video analysis report.

## 🛠️ Technologies Used

- Python
- Streamlit
- OpenCV
- Ollama
- Moondream Vision Model
- OpenAI Whisper
- NumPy

## ⚙️ Project Structure

Video-Analyzer/
│
├── app/
│   ├── __init__.py
│   ├── frames.py
│   ├── vision.py
│   ├── transcribe.py
│   ├── describe.py
│   └── pipeline.py
│
├── web_app.py
├── .gitignore
└── README.md

## 💻 Installation and Setup

**1. Clone the repository**
git clone YOUR_GITHUB_REPOSITORY_URL

**2. Open the project folder**
cd Video-Analyzer

**3. Create a virtual environment**
python -m venv venv

**4. Activate the virtual environment**
Windows:
venv\Scripts\activate

**5. Install required libraries**
pip install streamlit opencv-python ollama openai-whisper numpy

Also install FFmpeg and Ollama on your system.

**6. Download the Moondream model**
ollama pull moondream
Make sure Ollama is running before starting the application.

**7. Run the application**
streamlit run web_app.py

The application will open in your browser.

## 🔍 How It Works

1. Upload a video.
2. The application extracts important frames.
3. Moondream analyzes the extracted frames.
4. Whisper transcribes the audio.
5. The application generates an overall video summary.
6. Users can view the results and download the analysis report.

## 🎯 Project Objective

The main objective of this project is to simplify video understanding by combining computer vision and speech recognition techniques with locally running AI models.

## 👩‍💻 Developed By

**D. Sri Harshitha**
**AI and Software Engineering Enthusiast**
