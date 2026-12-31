# AI-Based Resume Screening & Candidate Matching System

**Academic Industry Project — B.Sc. Computer Science with Data Analytics (TCS Project Review)**

*Intelligent recruitment through NLP, machine learning, and explainable candidate matching.*

---

## 1. Overview

This modular **Python + Streamlit** web application helps recruiters screen, analyze, rank, and compare resumes against job descriptions using transparent, explainable Natural Language Processing and Machine Learning techniques.

**Core Fairness & Privacy Principles:**
- Uses only job-related information (skills, experience, education, projects, certifications).
- Never uses gender, age, religion, photograph, or sensitive personal characteristics.
- Never automatically rejects candidates — final hiring decisions always remain with human recruiters.
- Does not fabricate candidate fields or screening accuracy metrics. Missing fields display `"Not found"`.

---

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| NLP | NLTK (tokenization, stopwords, WordNet lemmatization) |
| Classic Similarity | Scikit-learn (`TfidfVectorizer` + Cosine Similarity) |
| Semantic Matching | Sentence-BERT (`sentence-transformers`, `all-MiniLM-L6-v2`) with caching |
| Explainability | Transparent component score breakdown + optional SHAP surrogate explainer |
| Resume Parsing | PyMuPDF (`fitz`) / `pdfplumber` for PDF, `python-docx` for DOCX |
| Visualization | Plotly |
| Database | MySQL-compatible schema (SQLAlchemy + PyMySQL) with automatic SQLite fallback |
| Reports | CSV and ReportLab PDF exports |
| Optional AI Add-on | Gemini API for interview question suggestions (works fully without an API key) |

---

## 3. Project Folder Structure

```text
AI_Resume_Screening_System/
├── app.py                        # Main Streamlit entry point & sidebar router
├── requirements.txt              # Python package dependencies
├── schema.sql                    # MySQL 8+ compatible database DDL
├── README.md                     # Documentation & deployment guide
├── .gitignore
├── .streamlit/
│   ├── config.toml               # Premium pastel-blue & white HR SaaS theme
│   └── secrets.toml.example      # Secrets template (copy to secrets.toml locally)
├── assets/
│   ├── hero_recruitment_ai.jpg   # Dashboard hero illustration
│   ├── upload_documents.jpg      # Bulk resume upload illustration
│   └── analytics_explainable.jpg # Explainable AI illustration
├── pages/
│   ├── dashboard.py              # Page 1: Welcome banner, 4 KPIs & Plotly charts
│   ├── job_management.py         # Page 2: CRUD for job descriptions + NLP extraction
│   ├── resume_upload.py          # Page 3: Single & bulk upload (up to 50 files, dedupe)
│   ├── resume_parsing.py         # Page 4: Parsing preview, synonym audit & NLP stages
│   ├── resume_screening.py       # Page 5: CountVectorizer, TF-IDF, SBERT & hybrid engine
│   ├── candidate_ranking.py      # Page 6: Search, filter, sort, shortlist, profile view
│   ├── explainability.py         # Page 7: Transparent score breakdown & optional SHAP
│   ├── skill_gap.py              # Page 8: Gap visualization & learning recommendations
│   ├── candidate_comparison.py   # Page 9: Side-by-side comparison (2-3 candidates)
│   ├── interview_generator.py    # Page 10: Role-based question suggestions
│   ├── analytics.py              # Page 11: Recruitment analytics, TCS stages & metrics
│   └── reports.py                # Page 12: CSV & PDF downloadable reports
├── src/
│   ├── database.py               # MySQL / SQLite database abstraction layer
│   ├── resume_parser.py          # PDF/DOCX extraction, contact/section parsing
│   ├── job_parser.py             # JD skill & keyword extractor
│   ├── preprocessing.py          # Cleaning, tokenization, stopwords, synonyms, lemmatization
│   ├── skill_extractor.py        # Taxonomy-based skill matching
│   ├── feature_engineering.py    # Experience & education rule-based scoring
│   ├── matching_model.py         # CountVectorizer, TF-IDF, Cosine Similarity, SBERT, Hybrid
│   ├── ranking.py                # Ranking, filtering, shortlist helpers
│   ├── explainability.py         # Factor breakdown + optional SHAP logistic surrogate
│   ├── evaluation.py             # Precision, Recall, F1, Confusion Matrix, ROC-AUC, P@K, NDCG
│   ├── interview_assistant.py    # Rule-based + optional Gemini question generator
│   └── report_generator.py       # CSV & ReportLab PDF builders
├── data/
│   └── sample_data/
│       ├── sample_jobs.json      # Clearly labeled synthetic sample JDs
│       └── sample_resumes.json   # Clearly labeled synthetic sample resumes (20 profiles)
└── tests/
    ├── test_parser.py
    ├── test_preprocessing.py
    └── test_matching.py
```

---

## 4. Complete Application Workflow

1. **Create or Load a Job Description** (`Job Management`): Enter title, company, description, required/preferred skills, minimum experience, and education. NLP automatically extracts keywords and skills.
2. **Upload Resumes** (`Resume Upload`): Upload a single PDF/DOCX resume or bulk-upload up to 50 resumes at once with a queue-clear button. Files are validated, hashed (SHA-256) to reject duplicates, parsed safely, and stored in the database. Clearly labeled synthetic sample resumes can also be loaded for viva demonstrations.
3. **Parse & Screen** (`Resume Parsing & Preprocessing` + `AI Resume Screening`): Audit extracted fields, stopword removal, abbreviation/synonym normalization, and lemmatization; then configure normalized hybrid weights (default illustrative settings: Skill 40%, Experience 20%, Education 10%, TF-IDF 15%, Sentence-BERT 15%) and run matching alongside `CountVectorizer` similarity.
4. **Rank & Shortlist** (`Candidate Ranking`): Sort candidates by hybrid score, filter by score threshold or shortlist status, search names/skills, inspect full profiles, and shortlist candidates manually.
5. **Explain & Analyze Gaps** (`Explainable AI`, `Skill Gap Analysis`, `Candidate Comparison`): Understand positive/negative factors contributing to every score, visualize missing skills with learning recommendations, and compare 2–3 candidates side by side.
6. **Prepare Interviews & Export** (`Interview Generator`, `Analytics`, `Reports`): Generate suggested role-based questions, review live recruitment analytics and labeled evaluation metrics, and export CSV/PDF reports.

---

## 5. Local Execution Instructions

```bash
# 1. Navigate to the project folder
cd AI_Resume_Screening_System

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Configure secrets for MySQL or Gemini API
cp .streamlit/secrets.toml.example .streamlit/secrets.toml

# 5. Run unit tests
python -m unittest discover -s tests -v

# 6. Launch the Streamlit application
streamlit run app.py
```

The application opens at `http://localhost:8501`.

---

## 6. Database Configuration (SQLite Fallback vs. MySQL Production)

- **Default Local & Streamlit Cloud Mode (`DB_BACKEND = "sqlite"`)**: Works out of the box with zero external setup, storing records in `data/resume_screening.db`.
- **Production MySQL Mode (`DB_BACKEND = "mysql"`)**: Run `schema.sql` on your externally hosted MySQL 8+ server (e.g., Aiven, Railway, AWS RDS, Google Cloud SQL), then configure `[mysql]` credentials in `.streamlit/secrets.toml` or Streamlit Community Cloud **App Settings → Secrets**. **Do not** assume `localhost` MySQL exists on Streamlit Cloud.

---

## 7. GitHub Upload & Streamlit Community Cloud Deployment

1. **Create a GitHub Repository** (e.g., `ai-resume-screening-system`).
2. **Push this project folder** (verify `.streamlit/secrets.toml` and `*.db` are ignored by `.gitignore`):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AI Resume Screening System"
   git branch -M main
   git remote add origin https://github.com/<your-username>/ai-resume-screening-system.git
   git push -u origin main
   ```
3. **Deploy on Streamlit Community Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
   - Click **New app**, choose your repository, branch `main`, and main file path `app.py`.
   - Open **Advanced settings → Secrets** and add your secrets from `.streamlit/secrets.toml.example` (leave `DB_BACKEND = "sqlite"` unless using a hosted MySQL database).
   - Click **Deploy**.

### Common Deployment Troubleshooting

- **NLTK LookupError**: `src/preprocessing.py` downloads `punkt`, `stopwords`, and `wordnet` automatically into a writable directory and gracefully falls back to regex tokenization if outbound network access is restricted.
- **Sentence-BERT Slow First Load**: The first call downloads `all-MiniLM-L6-v2` (~90 MB) and caches it with `@st.cache_resource`. If offline or memory-constrained, the engine falls back gracefully to TF-IDF + concept-weighted semantic scoring and clearly labels the active mode.
- **Memory Limit on Free Cloud Tier**: Keep `all-MiniLM-L6-v2` (lightweight 22M parameter model) and avoid loading multiple heavy transformer models simultaneously.
- **MySQL Connection Refused**: Ensure your hosted MySQL firewall allows connections from Streamlit Cloud and SSL settings match your provider.

---

## 8. Test Cases & Verification

Unit tests in `tests/` cover:
- `test_parser.py`: Contact extraction (email/phone/name), safe `"Not found"` fallbacks, SHA-256 duplicate hash detection, and file validation.
- `test_preprocessing.py`: Text cleaning, tokenization, stopword removal, lemmatization, keyword extraction, and skill extraction.
- `test_matching.py`: Weight normalization, TF-IDF + Cosine Similarity formula verification, experience/education scoring, hybrid scoring bounds `[0, 100]`, ranking order, and evaluation metrics (`Precision`, `Recall`, `F1`, `Precision@K`, `NDCG`).

Run all tests:
```bash
python -m unittest discover -s tests -v
```
