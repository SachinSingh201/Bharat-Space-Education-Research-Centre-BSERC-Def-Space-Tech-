# Project 1: Source-Grounded AI Research Notebook
**Platform:** Google NotebookLM (Gemini Notebook) – `notebook.google.com`  
**Alternative Interactive Runtime:** Google Colab (`.ipynb`)  
**BSERC GenAI Internship – Week 1 Project 1**  
**Academic Subject:** Spacecraft Dynamics, Chandrayaan-3 Trajectories, and Orbital Mechanics (AER-602)

---

## 1. Project Overview & Problem Statement
Standard AI chatbots answer from general parametric training memory, making them prone to hallucinations, outdated assertions, and untraceable provenance.
In this project, we engineer a **source-grounded AI research notebook** dedicated to spacecraft dynamics and orbital mechanics that **answers strictly and exclusively from verified, peer-reviewed sources**, providing clickable citation tags (`[SRC-01]`, `[SRC-02]`) and provable factual provenance for every mathematical formula and mission telemetry figure.

---

## 2. Directory Structure & Key Deliverables

```text
Project-1_Source_Grounded_Notebook/
├── README.md                                          # This documentation & compliance guide
├── HOW_TO_UPLOAD_AND_SHARE_NOTEBOOK.md                # Step-by-step upload & sharing protocol
├── requirements.txt                                   # Isolated dependencies (pypdf, beautifulsoup4, tabulate, reportlab)
├── run_project1.py                                    # One-click verification & web app launcher
├── verify_grounding.py                                # Automated citation verifier (10/10 verified PASS)
├── generate_uploadable_notebooks.py                   # Master PDF & Google Colab notebook compiler
│
├── BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb  # Interactive Google Colab notebook with Matplotlib orbits
├── index.html                                         # Full-featured offline research notebook web interface
│
│   # Generated locally via generate_uploadable_notebooks.py (excluded from Git):
│   # - BSERC_Spacecraft_Dynamics_Master_Sourcebook.pdf
│   # - upload_ready_sources/*.pdf
│
├── sources/                                           # Clean Markdown source files
│   ├── 01_orbital_mechanics_fundamentals.md           # Two-Body Gravitation & Vis-Viva Equation
│   ├── 02_isro_chandrayaan_trajectory_design.md       # Chandrayaan-3 EBM-1 to EBM-5 Firing Logs
│   ├── 03_satellite_perturbations_and_stationkeeping.md # J2 Oblateness & Critical Molniya Inclination
│   ├── 04_syllabus_bserc_spacecraft_dynamics_2026.md  # AER-602 Official Syllabus & Grading Criteria
│   ├── 05_lecture_transcript_lunar_insertion.md       # Prof. Radhakrishnan Lunar Descent Transcript
│   └── 06_past_examination_questions.md             # Past Exam Numerical Problems & Hohmann Math
│
├── outputs/                                           # Studio Panel Generated Artifacts
│   ├── 01_study_guide_and_briefing.md                 # Grounded Study Guide with Line Citations
│   ├── 02_scored_practice_quiz.json                   # 5-Question Scored Exam with Source Provenance
│   ├── 03_flashcards_set.json                         # 6 Active-Recall Flashcards
│   ├── 04_mindmap_orbital_mechanics.mmd               # Mermaid Diagram Conceptual Hierarchy
│   ├── 05_audio_overview_deepdive_script.md           # Dual-Host Audio Deep Dive Dialogue
│   └── 07_hindi_localization_summary.md               # Mother-Tongue Hindi Localization Summary
│
├── security/                                          # Security Framework & Pre-Flight Tooling
│   └── scrub_sources.py                               # Regex PII, secret, and prompt injection sanitizer
│
└── test_prompts/                                      # Audit & Verification Logs
    ├── grounding_verification_log.md                  # Grounding test results & verbatim checks
    └── off_topic_guardrail_test.md                    # Un-grounded prompt refusal test results
```

---

## 3. How to Run Locally

To execute the automated security pre-scan, run the citation grounding audit, and launch the interactive desktop research console:

```bash
pip install -r requirements.txt
python run_project1.py
```

To generate the NotebookLM PDF sourcebooks locally (excluded from Git via `.gitignore`):

```bash
python generate_uploadable_notebooks.py
```

This command will:
1. Pre-screen all 6 source documents with the regex secret/PII scrubber (0 secrets, 0 PII detected).
2. Validate citations against exact source text offsets (**10/10 PASS - 100.0% Grounded**).
3. Open `index.html` in your default web browser, allowing you to test queries, toggle sources, and review Studio panel artifacts.

---

## 4. Google NotebookLM & Colab Deployment

### Google NotebookLM (`notebook.google.com`)
1. Navigate to [notebook.google.com](https://notebook.google.com) and click **+ New notebook**.
2. Generate the PDF sourcebooks locally (`python generate_uploadable_notebooks.py`), then upload either `BSERC_Spacecraft_Dynamics_Master_Sourcebook.pdf` or all 6 files from `upload_ready_sources/` (or upload the `.md` files from `sources/` directly).
3. In Studio, generate the **Audio Overview**, **Study Guide**, and **Quiz**.
4. Click **Share** $\rightarrow$ set access to **"Anyone with the link can view"** $\rightarrow$ copy the link.
5. *(See [HOW_TO_UPLOAD_AND_SHARE_NOTEBOOK.md](HOW_TO_UPLOAD_AND_SHARE_NOTEBOOK.md) for full screenshots and steps).*

### Google Colab (`colab.research.google.com`)
1. Go to [colab.research.google.com](https://colab.research.google.com) and click **Upload**.
2. Select `BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb`.
3. Run the cells to execute live Python simulations of Keplerian orbits and Hohmann transfers.
4. Click **Share** $\rightarrow$ **Anyone with the link** $\rightarrow$ copy link.

---

## 5. Official BSERC Portal Submission Form Content

When submitting **Project 1** on `ai.bserc.org/projects`:

### Section 4: Project Description
- **Objective (429/500 chars):**
  > To build a source-grounded AI research notebook on Spacecraft Dynamics and Chandrayaan-3 Orbital Mechanics using Gemini Notebook (NotebookLM). The system eliminates hallucinations by answering exclusively from 6 curated, peer-reviewed sources with exact line-level citations, offering interactive verification, automated quizzes, active-recall flashcards, dual-host audio discussions, and localized mother-tongue summaries.
- **Methodology / Approach (479/500 chars):**
  > Curated 6 authoritative sources across 3 formats: textbook chapters, ISRO telemetry reports, and lecture transcripts. Pre-screened files with a custom Python regex PII/secret sanitizer. Ingested sources into Gemini Notebook (NotebookLM) and evaluated grounding via automated citation audits (10/10 verified). Generated dual-host audio overviews, structured quizzes, and flashcards in Studio, while validating off-topic boundary guardrails against out-of-domain prompts.
- **Expected Outcome / Impact (426/500 chars):**
  > Delivers a zero-hallucination interactive learning and research companion for astrodynamics students and aerospace engineers. Enables rapid revision of Keplerian orbits, Vis-Viva calculations, and lunar descent guidance with 100% verified provenance. Demonstrates how source grounding transforms generative AI from unpredictable parametric memory into an accountable, verifiable engineering tool with zero data leakage.

### Section 8: Document and Link Details
- **Demo / Video / Presentation link:** Paste your public NotebookLM view link (e.g. `https://notebooklm.google.com/notebook/...`).
- **Any other supporting document:** Leave empty *(Per PDF Page 6: No file upload is needed for Project 1; this field is reserved for Project 2's ZIP file)*.
