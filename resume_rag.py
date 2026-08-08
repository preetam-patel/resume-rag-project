import os
import re
import time

import fitz
import chromadb
from sentence_transformers import SentenceTransformer


RESUME_DIR = "resumes"
CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "resume_collection"


class ResumeRAG:

    def __init__(self):

        print("Loading embedding model...")

        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.client = chromadb.PersistentClient(
            path=CHROMA_DIR
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

        print("RAG system initialized.")

    def load_pdf(self, file_path):

        document = fitz.open(file_path)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    def extract_name(self, text, file_path):

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        if lines:
            return lines[0]

        return os.path.basename(file_path)

    def extract_skills(self, text):

        skills = [
            "Python",
            "Java",
            "JavaScript",
            "C++",
            "Django",
            "FastAPI",
            "Spring",
            "Selenium",
            "Playwright",
            "Pytest",
            "SQL",
            "AWS",
            "Azure",
            "Docker",
            "Kubernetes",
            "Jenkins",
            "Machine Learning",
            "Deep Learning",
            "NLP",
            "LLM",
            "RAG",
            "LangChain",
            "Pandas",
            "NumPy",
            "Power BI",
            "Tableau",
            "Git",
            "ETL",
            "Spark",
            "Airflow",
            "Linux",
            "Terraform"
        ]

        found = []

        text_lower = text.lower()

        for skill in skills:

            if skill.lower() in text_lower:
                found.append(skill)

        return found

    def extract_experience(self, text):

        patterns = [
            r"(\d+)\+?\s*years?\s+of\s+experience",
            r"(\d+)\+?\s*years?\s+experience"
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                return int(match.group(1))

        return 0

    def extract_education(self, text):

        keywords = [
            "B.Tech",
            "BTech",
            "BCA",
            "MCA",
            "M.Tech",
            "MTech",
            "Bachelor",
            "Master",
            "B.E",
            "BE"
        ]

        education = []

        for line in text.splitlines():

            line = line.strip()

            for keyword in keywords:

                if keyword.lower() in line.lower():

                    education.append(line)

                    break

        return education[:5]

    def chunk_document(
        self,
        text,
        chunk_size=1000,
        overlap=150
    ):

        paragraphs = re.split(
            r"\n\s*\n",
            text
        )

        chunks = []

        current_chunk = ""

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            if len(current_chunk) + len(paragraph) <= chunk_size:

                current_chunk += "\n" + paragraph

            else:

                if current_chunk:

                    chunks.append(
                        current_chunk.strip()
                    )

                overlap_text = current_chunk[-overlap:]

                current_chunk = (
                    overlap_text
                    + "\n"
                    + paragraph
                )

        if current_chunk:
            chunks.append(
                current_chunk.strip()
            )

        return chunks

    def process_resume(self, file_path):

        print(
            f"Processing: {file_path}"
        )

        text = self.load_pdf(file_path)

        if not text.strip():

            print("No text found.")

            return

        candidate_name = self.extract_name(
            text,
            file_path
        )

        skills = self.extract_skills(text)

        experience = self.extract_experience(text)

        education = self.extract_education(text)

        chunks = self.chunk_document(text)

        print(
            f"Created {len(chunks)} chunks"
        )

        embeddings = self.embedding_model.encode(
            chunks
        )

        ids = []

        documents = []

        metadatas = []

        for index, chunk in enumerate(chunks):

            chunk_id = (
                os.path.basename(file_path)
                + "_chunk_"
                + str(index)
            )

            ids.append(chunk_id)

            documents.append(chunk)

            metadatas.append({

                "resume_path": file_path,

                "candidate_name":
                    candidate_name,

                "skills":
                    ", ".join(skills),

                "experience_years":
                    experience,

                "education":
                    " | ".join(education)
            })

        self.collection.upsert(

            ids=ids,

            documents=documents,

            embeddings=embeddings.tolist(),

            metadatas=metadatas
        )

    def build_database(self):

        start_time = time.perf_counter()

        if not os.path.exists(RESUME_DIR):

            print(
                "resumes folder does not exist."
            )

            return

        files = [

            os.path.join(
                RESUME_DIR,
                filename
            )

            for filename in os.listdir(
                RESUME_DIR
            )

            if filename.lower().endswith(".pdf")
        ]

        print(
            f"Found {len(files)} resumes."
        )

        if len(files) < 30:

            print(
                "WARNING: Assignment requires "
                "30+ resumes."
            )

        for file_path in files:

            self.process_resume(
                file_path
            )

        elapsed = (
            time.perf_counter()
            - start_time
        )

        print(
            f"\nDatabase creation completed "
            f"in {elapsed:.2f} seconds."
        )

        print(
            "Total chunks stored:",
            self.collection.count()
        )


if __name__ == "__main__":

    rag = ResumeRAG()

    rag.build_database()