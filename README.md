# 🚀 AI Career Path Finder

**AI Career Path Finder** is a high-performance career intelligence tool developed by **Nagalakshmi N U**. It uses state-of-the-art Natural Language Processing (NLP) to analyze professional resumes and map them against a database of 2,000+ job roles to identify the ideal career trajectory.

---

## 🛠️ Key Features
* **Neural Engine Logs:** A real-time system log that displays the AI's "thinking" process, including text extraction, vectorization, and similarity calculation.
* **Semantic Matching:** Uses the `all-MiniLM-L6-v2` Transformer model to understand the meaning of your experience, not just keywords.
* **Skill Gap Analysis:** Automatically identifies technical skills missing from your resume that are required for your target role.
* **Learning Roadmap:** Provides direct YouTube curriculum links for every identified skill gap to help users reach a 100% match score.
* **Intelligence Reports:** Exports a professional PDF analysis report for offline use.

---

## 🧠 How the AI Alignment Works

The system doesn't just look for words; it understands professional context. Here is the technical breakdown:

### 1. Vector Embedding
The AI converts your resume and the job descriptions into **High-Dimensional Vectors**. Because it uses a Transformer model, the system understands that "Building Web Apps" and "Frontend Development" are semantically similar even if the words differ.

### 2. Cosine Similarity
The system calculates the mathematical "distance" between your resume vector and the job vectors using `util.cos_sim`.
* **100% Score:** Perfect alignment with the job architecture.
* **Below 60%:** Suggests a need for significant skill updates or a different career path.

### 3. Skill Gap Detection
Once the best role is identified, the engine performs a comparison logic to find keywords in the job description that are missing from your resume, generating a custom roadmap for you.

---

## 📈 Score Interpretation Guide

| Score Range | Meaning | Recommended Action |
| :--- | :--- | :--- |
| **85% - 100%** | **High Alignment** | You are ready to apply for this role today. |
| **60% - 84%** | **Potential Match** | Use the "Roadmap" section to learn the identified missing skills. |
| **0% - 59%** | **Low Alignment** | Consider updating your resume details or exploring a new field. |

---

## 💻 Installation & Setup

1. **Install the required libraries:**
    ```bash
    pip install streamlit pandas sentence-transformers torch PyPDF2 fpdf plotly
    ```

2. **Ensure your files are organized:**
    * `app.py`
    * `brain.py`
    * `style.css`
    * `job_descriptions.csv.csv`

3. **Run the application:**
    ```bash
    streamlit run app.py
    ```

---

## 👤 Author
**Developed by Nagalakshmi N U** This project was built as a personal AI career intelligence tool to showcase the power of modern NLP in professional development.