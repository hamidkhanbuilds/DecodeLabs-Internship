# TechMatch — AI Career Recommender
### Project 3 | AI Recommendation Logic | DecodeLabs Batch 2026

---

## What This Does

TechMatch is a content-based recommendation engine that maps a user's skills to the most relevant tech career paths. Select your skills, and the system uses TF-IDF weighting plus Cosine Similarity to score every job role in the dataset and return the top matches — ranked by alignment, not popularity.

---

## How the Algorithm Works

The pipeline follows four steps from the project brief:

**1. Ingestion** — User selects a minimum of 3 skills via the interface. These are captured and normalized to match the dataset vocabulary.

**2. Scoring** — Each skill is vectorized using TF-IDF (Term Frequency × Inverse Document Frequency). The same vocabulary space is used for both the user profile and every job role in `raw_skills.csv`. Cosine Similarity is then computed between the user vector and each role vector.

**3. Sorting** — All roles are ranked in descending order by similarity score.

**4. Filtering** — Only the Top-N results (configurable, default 3) are returned to prevent information overload.

**Why TF-IDF over binary matching?**
Binary overlap treats every skill equally. TF-IDF penalizes skills that appear across many roles (like "python") and rewards skills specific to fewer roles (like "reinforcement_learning"), giving more accurate recommendations.

**Why Cosine Similarity over Euclidean distance?**
Euclidean distance is sensitive to vector magnitude. Cosine Similarity only measures angular alignment — so a focused 3-skill profile matches just as accurately as a broad 10-skill one.

**TF-IDF and Cosine Similarity are implemented from scratch** — no sklearn, no shortcuts.

---

## Project Structure

```
project3/
├── app.py           Streamlit UI
├── engine.py        TF-IDF + Cosine Similarity logic (no sklearn)
├── raw_skills.csv   25 job roles with skill tags
├── requirements.txt Dependencies
└── README.md
```

---

## Setup & Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`

---

## Dataset

`raw_skills.csv` contains 25 tech job roles spanning Data Science, DevOps, Backend, Frontend, AI/ML, Cybersecurity, Blockchain, Robotics, and more. Each role has space-separated skill tags. To add more roles:

```
job_role,skills
Your Role,skill_one skill_two skill_three
```

---

## Key Concepts Demonstrated

- Content-Based Filtering (no historical user data required)
- TF-IDF feature extraction built from scratch
- Cosine Similarity computed without ML libraries
- Cold Start bypass via mandatory minimum 3-skill input
- Top-N filtering to prevent choice overload
