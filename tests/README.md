# Resume RAG and Job Matching System

## About the Project

This project is a Resume RAG and Job Matching System. The main purpose of the project is to take a set of resumes, store their information in a vector database, and find the most suitable candidates for a given job description.

Instead of matching only exact keywords, the system uses embeddings and semantic search to understand the similarity between the job description and the candidate's resume.

It also uses keyword matching for important skills and gives each candidate a match score.

---

## What This Project Does

The application mainly has two parts:

### 1. Resume RAG

The resume processing pipeline:

* Reads resume PDF files
* Extracts the text from resumes
* Splits the resume into smaller chunks
* Extracts basic candidate information
* Creates embeddings for the chunks
* Stores the embeddings in ChromaDB

### 2. Job Matching

The job matching system:

* Takes a job description
* Converts the job description into an embedding
* Searches the resume vector database
* Finds the most relevant resumes
* Checks important skills using keyword matching
* Considers experience requirements
* Calculates a score between 0 and 100
* Returns the top 10 candidates

---

## Project Flow

```text
Resume PDFs
    |
    v
Extract Resume Text
    |
    v
Chunk Documents
    |
    v
Generate Embeddings
    |
    v
Store in ChromaDB
    |
    |
    |       Job Description
    |              |
    |              v
    |       Generate Embedding
    |              |
    +--------------+
                   |
                   v
             Semantic Search
                   |
                   v
             Keyword Matching
                   |
                   v
              Ranking
                   |
                   v
             Top 10 Candidates
```

---

## Technologies Used

* Python
* ChromaDB
* Sentence Transformers
* Hugging Face
* PyMuPDF
* Pandas
* NumPy
* Scikit-learn
* Pytest
* Jupyter Notebook
* VS Code

The embedding model used in this project is:

```text
all-MiniLM-L6-v2
```

The model runs locally, so an OpenAI API key is not required for the current implementation.

---

## Project Structure

```text
resume-rag-project/
│
├── resumes/
│   ├── resume_01.pdf
│   ├── resume_02.pdf
│   ├── ...
│   └── resume_30.pdf
│
├── job_descriptions/
│   ├── jd_01_python_ai.txt
│   ├── jd_02_qa_automation.txt
│   ├── jd_03_data_engineer.txt
│   ├── jd_04_devops.txt
│   └── jd_05_ml_engineer.txt
│
├── tests/
│   ├── test_resume_rag.py
│   └── test_job_matcher.py
│
├── notebook/
│   └── rag_experiments.ipynb
│
├── resume_rag.py
├── job_matcher.py
├── test_all_jds.py
├── requirements.txt
├── ground_truth.csv
├── README.md
└── .gitignore
```

The `chroma_db` folder is generated when the RAG pipeline is run and is not uploaded to GitHub.

---

## Dataset

For this project, I used 30 synthetic resumes.

The resumes cover different technical profiles such as:

* Python Developer
* AI Engineer
* Machine Learning Engineer
* QA Automation Engineer
* SDET
* Data Engineer
* DevOps Engineer
* Backend Developer
* Cloud Engineer
* Data Scientist
* MLOps Engineer
* LLM Engineer

I also created 5 sample job descriptions:

1. Python AI Engineer
2. QA Automation Engineer
3. Data Engineer
4. DevOps Engineer
5. Machine Learning Engineer

The resumes are fictional and are only used for project testing and demonstration.

---

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-rag-project.git
```

Then:

```bash
cd resume-rag-project
```

### 2. Create a virtual environment

On Windows:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install the required packages

```powershell
pip install -r requirements.txt
```

---

## Process the Resumes

Run:

```powershell
python resume_rag.py
```

This reads the resumes from the `resumes` folder and processes them.

The pipeline extracts the text, creates chunks, generates embeddings and stores the data in ChromaDB.

---

## Run Job Matching

After processing the resumes, run:

```powershell
python job_matcher.py
```

The output contains the matching candidates along with their scores and matched skills.

A typical result looks like:

```json
{
  "candidate_name": "Aarav Mehta",
  "resume_path": "resumes/resume_01.pdf",
  "match_score": 92,
  "matched_skills": [
    "Python",
    "Machine Learning",
    "NLP"
  ],
  "relevant_excerpts": [
    "Worked on Python based machine learning applications..."
  ],
  "reasoning": "Strong match based on the required Python, ML and NLP skills."
}
```

---

## Test All Job Descriptions

To test the system against all five job descriptions:

```powershell
python test_all_jds.py
```

This displays the top candidates for each job description.

---

## Run Tests

The project also contains automated tests.

Run:

```powershell
python -m pytest -v
```

The tests are used to check the main RAG and job matching functionality.

---

## Jupyter Notebook

The project contains a notebook:

```text
notebook/rag_experiments.ipynb
```

The notebook is used for experimentation and analysis.

It covers:

* Resume dataset
* Document chunking
* Embeddings
* ChromaDB
* Semantic search
* Keyword search
* Hybrid search
* Candidate retrieval
* Top-K results
* Match scores
* Retrieval accuracy
* Search latency

---

## Semantic Search

One of the main parts of the project is semantic search.

For example, a job description might say:

```text
Looking for an engineer who has experience
building machine learning applications using Python.
```

A resume may contain:

```text
Developed predictive models and AI applications
using Python and machine learning.
```

Even though the sentences are not exactly the same, embeddings can identify that they are related.

---

## Hybrid Search

The project does not depend only on semantic similarity.

Important skills are also checked using keyword matching.

For example:

```text
Python
AWS
Docker
SQL
Machine Learning
NLP
RAG
```

The semantic and keyword results are then used for candidate ranking.

---

## Candidate Score

Each candidate receives a score from:

```text
0 - 100
```

The score is based on things such as:

* Similarity to the job description
* Required technical skills
* Matching skills
* Years of experience
* Relevant resume content

The system also provides reasoning so that the result is easier to understand.

---

## Performance

The project measures retrieval performance using:

### Retrieval Latency

The time required to search and rank the candidates.

### Precision@10

The percentage of relevant candidates found within the top 10 results.

The file:

```text
ground_truth.csv
```

contains the expected relevant candidates for the sample job descriptions and can be used for evaluation.

The actual performance numbers should be recorded from the local machine when running the notebook.

---

## Testing

The project was tested using:

```powershell
python -m pytest -v
```

It can also be tested against all five job descriptions using:

```powershell
python test_all_jds.py
```

---

## Demo

The demo video will show:

1. Project structure
2. Resume processing
3. ChromaDB creation
4. Job description matching
5. Top 10 candidates
6. Match scores
7. Automated tests
8. Jupyter notebook experiments
9. Retrieval accuracy and latency

---

## Future Improvements

Some improvements I would like to add in the future:

* Better resume section detection
* More accurate metadata extraction
* Better hybrid ranking
* Cross-encoder reranking
* More resumes and job descriptions
* Web interface for recruiters
* REST API
* LLM-based candidate summaries
* Better experience and skill filtering

---

## Author

**Preetam Patel**

This project was created as part of a RAG and semantic search learning assignment.
