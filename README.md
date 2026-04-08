# AI-Powered Interview Coach

We’ve all come across virtual recruiters like Alex or Jammie during online applications—those AI systems that ask questions, evaluate responses, and somehow decide how well you did.

Ever wondered how they actually work?

So I thought to give it a try.

---

## Overview

**AI-Powered Interview Coach** is a smart interview simulation tool that:
- Asks realistic interview questions  
- Evaluates your responses using AI  
- Provides structured feedback  
- Generates a final performance score  

It’s designed to help you practice, improve, and gain confidence before real interviews.

---

## Model Details

This project uses:

- **gemma4:31b-cloud**  
- Memory-enabled interaction for better context retention  
- End-to-end evaluation pipeline that provides a **complete score per answer and at the end** 

---

## Features

-  Interactive interview simulation  
-  Context-aware questioning (memory enabled)  
- Final performance scoring  
- Two modes of usage:
  - **Streamlit UI** – clean interface with final evaluation  
  - **CLI (main.py)** – detailed feedback after every answer and final evaluation

---

## Installation & Setup

Clone the repository:

```bash
git clone <your-repo-link>
cd <your-repo-name>
```

### 🔹 Create Virtual Environment

```bash
python -m venv venv
```

### 🔹 Activate Virtual Environment

**On Windows:**
```bash
venv\Scripts\activate
```

**On Mac/Linux:**
```bash
source venv/bin/activate
```

### 🔹 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### 🖥️ Option 1: Streamlit UI (Recommended)

For a full interactive UI experience:

```bash
streamlit run app.py
```

📌 **Note:** In the Streamlit version, feedback is provided **only at the end** along with your final score.

---

### 💻 Option 2: Command Line Mode

To run in terminal:

```bash
python main.py
```

📌 **Note:** In `main.py`, you receive **feedback after every answer submitted**, making it ideal for step-by-step improvement.

---

## 📌 How It Works

1. The system asks interview questions  
2. You respond (via UI or CLI)  
3. The AI evaluates your answer  
4. Feedback is generated:
   - **Immediately (CLI mode)**  
   - **At the end (Streamlit UI)**  
5. A **final score** is calculated  

---

## 🎯 Use Cases

- Interview preparation  
- Practicing behavioral & technical questions  
- Improving communication skills  
- Self-evaluation before real interviews  

---

## 🔮 Future Improvements

- More domain-specific interview modes  
- Voice-based interaction  
- Resume-based question generation  
- Advanced analytics & performance tracking  

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 💡 Final Thoughts

AI interviewers are already shaping hiring processes.  
Understanding them—and practicing with them—can give you a real edge.

This project is a step toward making that accessible to everyone.
