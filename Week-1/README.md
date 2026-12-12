# Week 1 — Foundation & Interactive GenAI Projects

**Bharat Space Education Research Centre (BSERC) – GenAI Internship**

Week 1 focuses on building verifiable, grounded AI research workflows and self-contained offline interactive web applications without external CDN dependencies.

---

## Projects Included

### 1. [Project 1: Source-Grounded AI Research Notebook](Project-1_Source_Grounded_Notebook/README.md)
- **Domain:** Spacecraft Dynamics, Chandrayaan-3 Trajectories & Orbital Mechanics (`AER-602`)
- **Highlights:**
  - 6 curated Markdown source documents (`sources/`)
  - Pre-flight PII, secret, and prompt-injection scanner (`security/scrub_sources.py`)
  - Automated citation verification (`verify_grounding.py`)
  - Studio artifacts: study guide, quiz JSON, flashcards, Mermaid mind map, audio script, and Hindi localization summary (`outputs/`)
  - Offline interactive research notebook UI (`index.html`) and Google Colab notebook (`BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb`)
  - Local PDF generator (`generate_uploadable_notebooks.py`) to build NotebookLM upload PDFs on demand

**Run locally:**
```bash
cd Project-1_Source_Grounded_Notebook
pip install -r requirements.txt
python run_project1.py
```

---

### 2. [Project 2: Thinking in HTML](Project-2_Thinking_in_HTML/README.md)
- **Highlights:**
  - Flagship portfolio hub (`index.html`) + 5 standalone single-file HTML apps (`apps/`)
  - Zero external CDN dependencies; strict `connect-src 'none'` Content Security Policy
  - Full 4-part prompt iteration log (`prompts.md`)
  - Automated submission ZIP validator & packager (`build_zip.py`)

**Applications in `apps/`:**
1. [`01_revision_dashboard.html`](Project-2_Thinking_in_HTML/apps/01_revision_dashboard.html) — Spacecraft Dynamics Revision & Exam Dashboard
2. [`02_money_explorer.html`](Project-2_Thinking_in_HTML/apps/02_money_explorer.html) — Personal Finance Explorer & Duplicate Auditor
3. [`03_solar_orbit_model.html`](Project-2_Thinking_in_HTML/apps/03_solar_orbit_model.html) — Keplerian Orbital Mechanics Canvas Simulator
4. [`04_decision_helper.html`](Project-2_Thinking_in_HTML/apps/04_decision_helper.html) — Multi-Criteria Decision Matrix (MCDA)
5. [`05_interactive_deck.html`](Project-2_Thinking_in_HTML/apps/05_interactive_deck.html) — Autonomous Deep-Space Systems Keynote Deck

**Run locally:**
Open `Project-2_Thinking_in_HTML/index.html` in a browser, or package the archive:
```bash
cd Project-2_Thinking_in_HTML
python build_zip.py
```
