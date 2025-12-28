# Lecture Voice-to-Notes Generator

## 🚀 How to Run the Project

### One-Click Startup (Windows)
1. Double-click the `run_app.bat` file in the root directory.
2. It will automatically:
   - Create a Python virtual environment.
   - Install all required dependencies.
   - Start the Backend API server.
   - Open the Frontend `index.html` in your browser.
   - Open the API Documentation (`/docs`) in your browser.

### Manual Setup

#### 1. Backend Setup
```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```
The API will run at `http://127.0.0.1:8000`

#### 2. Frontend Setup
Simply open `frontend/index.html` in any web browser.

---

## 📘 PROJECT DESCRIPTION

### **Lecture Voice-to-Notes Generator with User Authentication and History Management**

---

### 🔷 1. Overview of the Project

The **Lecture Voice-to-Notes Generator** is a **dynamic AI-based web application** designed to help students automatically convert lecture audio into structured study material.
The system allows **users to register, log in, and access their previous lecture history**, similar to platforms like ChatGPT.

Once a user uploads or records a lecture, the system dynamically:

* Converts speech into text
* Summarizes the lecture
* Generates clean notes
* Creates quizzes and flashcards
* Stores everything securely under the user’s account

Each user can revisit their past lectures anytime.

---

### 🔷 2. Why This Project Is Needed (Problem Context)

Students often face these problems:

* Cannot listen and write notes simultaneously
* Miss important points during lectures
* Recorded lectures are long and time-consuming
* Notes are unstructured and inconsistent

Existing systems do not provide **personalized, stored, AI-generated learning content**.
This project solves the problem by using **speech recognition, generative AI, and secure user accounts**.

---

### 🔷 3. What Exactly We Are Doing (Simple Explanation)

We are building a **web-based AI system** that works as follows:

1. A **user registers or logs in**
2. The user uploads a **lecture audio file**
3. The system converts the audio into **text**
4. AI generates:

   * Summary notes
   * Key points
   * MCQs and flashcards
5. All generated data is **saved to the user’s account**
6. The user can **view previous lectures anytime**

➡️ Everything is **dynamic**
➡️ No fixed data
➡️ Output changes for every lecture

---

### 🔷 4. System Architecture (High-Level Design)

### Architecture Flow:

1. User Interface (Web App)
2. Authentication Module
3. Audio Processing Module
4. Speech-to-Text Engine
5. NLP & Generative AI Engine
6. Database Storage
7. User Dashboard Output

---

### 🔷 5. Detailed Module Description

#### 🔐 Module 1: User Authentication

* User Registration
* Secure Login
* Password encryption
* Session management

#### 🎧 Module 2: Lecture Audio Upload

* Supports MP3 / WAV files
* Stores audio on server
* Linked with user ID

#### 🗣️ Module 3: Speech-to-Text Conversion

* Converts lecture audio → text
* Handles accents and pauses
* Produces raw transcript

#### 🧹 Module 4: Text Pre-Processing

* Removes fillers (uh, um)
* Sentence segmentation
* Keyword extraction

#### 🧠 Module 5: AI Notes & Quiz Generator

Using Generative AI:

* Converts text into:

  * Bullet notes
  * Headings
  * Definitions
* Generates:

  * MCQs
  * Short questions
  * Flashcards

#### 💾 Module 6: Database & History Storage

Stores:

* User details
* Lecture audio
* Transcript
* Notes
* Quiz data

#### 📊 Module 7: User Dashboard

* View all previous lectures
* Click → open notes
* Download PDF
* Re-attempt quizzes

---

### 🔷 6. Dynamic Nature of the System (IMPORTANT)

This project is **fully dynamic**:

* Any lecture → new output
* Any user → personalized data
* No static templates
* AI generates content at runtime

📢 Viva Line:

> “The system dynamically processes lecture audio using AI and stores personalized learning history for each user.”

---

### 🔷 7. Technology Stack Used

#### Frontend

* HTML
* CSS
* JavaScript
* Bootstrap / Tailwind

#### Backend

* Python
* FastAPI / Flask

#### AI APIs

* Speech-to-Text API
* Generative AI API (summarization & quizzes)

#### Database

* MongoDB / MySQL

#### Security

* JWT authentication
* Password hashing

---

### 🔷 8. Layout Design (UI Pages)

#### 🌐 Website Layout

1. Home Page
2. Login Page
3. Register Page
4. User Dashboard
5. Upload Lecture Page
6. Notes & Quiz View Page

---

### 🔷 9. Advantages of the Proposed System

* Saves time
* Improves learning efficiency
* Personalized content
* Easy to use
* Real-world applicability

---

### 🔷 10. Future Enhancements

* Live lecture transcription
* Multilingual support
* Formula extraction
* Mobile app version

---

### 🔷 11. One-Line Final Summary (Very Important)

> “This project presents a dynamic AI-based lecture voice-to-notes system with secure user authentication, personalized data storage, and automatic generation of structured notes and quizzes.”

---
