# 🎙️ Voice Interview Simulation System

An End-to-End Voice Interview Simulation Framework built using Python that simulates a complete interview process using:

**Microphone → Speech-to-Text (STT) → AI Interviewer → Text-to-Speech (TTS)**

The system listens to candidate responses, converts speech into text, evaluates answers using an AI interview engine, provides spoken feedback, and generates validation reports with logging support.

---

## 📌 Features

* 🎤 Microphone Input Capture
* 🗣️ Speech-to-Text Conversion
* 🤖 AI-Based Interview Question Engine
* 🔊 Text-to-Speech Feedback
* ⏳ Timeout Handling
* 🚫 User Interruption Handling
* 📋 Automated Validation Report Generation
* 📝 Logging and Monitoring
* ✅ End-to-End Testing Support
* 🏗️ Modular and Scalable Architecture

---

## 📂 Project Structure

```text
voice_interview_simulation/
│
├── app.py
├── interviewer.py
├── microphone.py
├── speech_to_text.py
├── text_to_speech.py
├── validator.py
├── requirements.txt
│
├── logs/
│   └── interview.log
│
├── reports/
│   └── validation_report.txt
│
└── tests/
    └── test_e2e.py
```

---

## ⚙️ Technology Stack

* Python 3.x
* SpeechRecognition
* PyAudio
* pyttsx3
* Logging Module
* PyTest

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/voice-interview-simulation.git

cd voice-interview-simulation
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Required Packages

```txt
speechrecognition
pyttsx3
pyaudio
pytest
```

Install manually:

```bash
pip install SpeechRecognition
pip install pyttsx3
pip install pyaudio
pip install pytest
```

---

## ▶️ Running the Project

```bash
python app.py
```

Expected Output:

```text
==================================================
VOICE INTERVIEW SIMULATION STARTED
==================================================

Question:
Tell me about yourself

Listening...

Candidate Answer:
I am Madhur Patil pursuing B.Tech in Information Technology.

Feedback:
Good answer.
```

---

## 🔄 Interview Flow

```text
Start
   │
   ▼
Ask Question
   │
   ▼
Capture Voice
   │
   ▼
Speech-to-Text
   │
   ▼
Evaluate Response
   │
   ▼
Text-to-Speech Feedback
   │
   ▼
Log Results
   │
   ▼
Generate Report
   │
   ▼
End
```

---

## 🛡️ Error Handling

The system handles multiple real-world scenarios:

### Timeout Handling

If the candidate does not respond within the configured time limit.

```python
audio = mic.listen(timeout=10)
```

Output:

```text
You did not respond within 10 seconds.
```

### Speech Recognition Failure

When speech cannot be recognized.

```text
Sorry, I could not understand your answer.
```

### User Interruption

Supports keyboard interruption.

```text
Ctrl + C
```

Output:

```text
Interview interrupted by user.
```

### Microphone Errors

Handles microphone disconnection and hardware issues.

### Service Errors

Handles speech recognition service failures.

---

## 📊 Validation Report

After interview completion, the system automatically generates:

```text
reports/validation_report.txt
```

Sample:

```text
VOICE INTERVIEW E2E REPORT
==================================================

Question:
Tell me about yourself

Answer:
I am Madhur Patil pursuing B.Tech IT.

Feedback:
Good answer.

STATUS : PASSED
```

---

## 📝 Logging

Application logs are stored in:

```text
logs/interview.log
```

Example:

```text
2025-05-31 20:15:10 - Interview Started
2025-05-31 20:15:25 - Question Asked
2025-05-31 20:15:40 - Answer Received
```

---

## 🧪 Running Tests

Execute automated tests:

```bash
pytest
```

Example Output:

```text
============================
1 passed
============================
```

---

## 🎯 Deliverables

* End-to-End Voice Interview Simulation
* Microphone Integration
* Speech-to-Text Conversion
* AI Interview Engine
* Text-to-Speech Feedback
* Error Handling Framework
* Validation Reporting
* Automated Testing
* Logging Mechanism

---

## 🔮 Future Enhancements

* OpenAI GPT Integration
* Dynamic Interview Question Generation
* Candidate Scoring System
* Web Dashboard
* Interview Analytics
* Database Storage
* Multi-Language Support
* Real-Time Performance Metrics

---

## 👨‍💻 Author

**Madhur Patil**

B.Tech Information Technology

Voice Interview Simulation Project

Academic / Internship Project
