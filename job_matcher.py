import re
import time
import json

from resume_rag import ResumeRAG


class JobMatcher:

    def __init__(self):

        self.rag = ResumeRAG()

        self.skills = [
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

    def extract_skills(self, text):

        found = []

        text_lower = text.lower()

        for skill in self.skills:

            if skill.lower() in text_lower:

                found.append(skill)

        return found

    def extract_required_experience(
        self,
        job_description
    ):

        patterns = [
            r"(\d+)\+?\s*years?\s+of\s+experience",
            r"(\d+)\+?\s*years?\s+experience"
        ]

        years = []

        for pattern in patterns:

            matches = re.findall(
                pattern,
                job_description,
                re.IGNORECASE
            )

            years.extend(
                int(x)
                for x in matches
            )

        if years:
            return max(years)

        return 0

    def semantic_search(
        self,
        job_description,
        top_k=10
    ):

        query_embedding = (
            self.rag.embedding_model.encode(
                [job_description]
            )
        )

        start = time.perf_counter()

        results = self.rag.collection.query(

            query_embeddings=
                query_embedding.tolist(),

            n_results=top_k
        )

        latency = (
            time.perf_counter()
            - start
        )

        return results, latency

    def calculate_score(
        self,
        job_description,
        candidate
    ):

        jd_skills = self.extract_skills(
            job_description
        )

        candidate_skills = (
            candidate["skills"]
        )

        matched_skills = [

            skill

            for skill in jd_skills

            if skill in candidate_skills
        ]

        if jd_skills:

            skill_score = (
                len(matched_skills)
                / len(jd_skills)
            ) * 60

        else:

            skill_score = 60

        required_years = (
            self.extract_required_experience(
                job_description
            )
        )

        candidate_years = (
            candidate["experience_years"]
        )

        if required_years == 0:

            experience_score = 30

        elif candidate_years >= required_years:

            experience_score = 30

        else:

            experience_score = (
                candidate_years
                / required_years
            ) * 30

        score = (
            skill_score
            + experience_score
        )

        return (
            min(round(score), 100),
            matched_skills
        )

    def match_job(
        self,
        job_description
    ):

        results, latency = (
            self.semantic_search(
                job_description,
                top_k=10
            )
        )

        candidates = {}

        documents = results["documents"][0]

        metadatas = results["metadatas"][0]

        for document, metadata in zip(
            documents,
            metadatas
        ):

            path = metadata[
                "resume_path"
            ]

            if path not in candidates:

                candidates[path] = {

                    "candidate_name":
                        metadata[
                            "candidate_name"
                        ],

                    "resume_path":
                        path,

                    "skills":
                        metadata[
                            "skills"
                        ].split(", ")
                        if metadata["skills"]
                        else [],

                    "experience_years":
                        int(
                            metadata[
                                "experience_years"
                            ]
                        ),

                    "excerpts": []
                }

            candidates[path][
                "excerpts"
            ].append(document)

        ranked = []

        for candidate in (
            candidates.values()
        ):

            score, matched_skills = (
                self.calculate_score(
                    job_description,
                    candidate
                )
            )

            reasoning = (
                f"Matched "
                f"{len(matched_skills)} "
                f"skills. Candidate has "
                f"{candidate['experience_years']} "
                f"years of experience."
            )

            ranked.append({

                "candidate_name":
                    candidate[
                        "candidate_name"
                    ],

                "resume_path":
                    candidate[
                        "resume_path"
                    ],

                "match_score":
                    score,

                "matched_skills":
                    matched_skills,

                "relevant_excerpts":
                    candidate[
                        "excerpts"
                    ][:3],

                "reasoning":
                    reasoning
            })

        ranked.sort(
            key=lambda x:
                x["match_score"],
            reverse=True
        )

        return {

            "job_description":
                job_description,

            "top_matches":
                ranked[:10],

            "latency_ms":
                round(
                    latency * 1000,
                    2
                )
        }


if __name__ == "__main__":

    matcher = JobMatcher()

    job_description = """
    Senior Python AI Engineer.

    Must Have:
    Python
    Machine Learning
    NLP
    SQL
    REST APIs
    5+ years experience

    Good to Have:
    RAG
    LangChain
    Docker
    AWS
    """

    result = matcher.match_job(
        job_description
    )

    print(
        json.dumps(
            result,
            indent=2
        )
    )