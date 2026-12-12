# Bharat Space Education Research Centre (BSERC) – Def-Space-Tech & GenAI Projects

A curated repository of **Week 1** and **Week 2** engineering deliverables, interactive offline web applications, source-grounded AI research tooling, and security-first project architectures developed for the **BSERC GenAI Internship (Def-Space-Tech)**.

> **Repository Policy:** Large binary assets, PDF handouts/generated sourcebooks, virtual environments (`.venv/`), and build archives (`.zip`) are excluded from version control via `.gitignore`. All source documents, code, interactive HTML applications, and generator scripts are included and reproducible locally.

---

## Repository Structure

```text
.
├── README.md                              # Repository overview & quick-start guide
├── MASTER_PROJECTS_ROADMAP.md             # End-to-end 2-week curriculum & architecture blueprint
├── SECURITY_FRAMEWORK.md                  # Unified defensive coding & CSP baseline standards
├── .gitignore                             # Excludes .venv, *.pdf, *.zip, and temporary artifacts
│
├── Week-1/                                # Implemented Source-Grounded AI & Single-File HTML Tools
│   ├── README.md                          # Week 1 overview and run instructions
│   ├── Project-1_Source_Grounded_Notebook/
│   └── Project-2_Thinking_in_HTML/
│
└── Week-2/                                # 17 Project Specifications Across 4 Technical Sections
    ├── README.md                          # Week 2 index across Sections A–D
    ├── Section-A_Web_Tools/               # 5 Offline In-Browser Web Tool Specs
    ├── Section-B_Phone_Apps_and_Games/    # 3 Mobile App & Game Specs
    ├── Section-C_Chrome_Extensions/         # 6 Manifest V3 Chrome Extension Specs
    └── Section-D_Video_Skills_Design/     # 3 Video Pipeline, Agent Skill & UI Redesign Specs
```

---

## Week 1 — Implemented Projects

| Project | Summary | Key Deliverables | Guide |
| :--- | :--- | :--- | :--- |
| **Project 1: Source-Grounded AI Notebook** | Zero-hallucination research notebook for Spacecraft Dynamics & Chandrayaan-3 Orbital Mechanics (`AER-602`) backed by 6 curated sources, PII/secret pre-flight scrubbing, automated citation checks, Studio artifacts, and a Colab notebook. | `index.html`, `run_project1.py`, `verify_grounding.py`, `generate_uploadable_notebooks.py`, `BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb`, `sources/`, `outputs/`, `security/`, `test_prompts/` | [Project 1 README](Week-1/Project-1_Source_Grounded_Notebook/README.md) |
| **Project 2: Thinking in HTML** | Suite of 5 standalone, zero-CDN, offline-first single-file HTML applications with strict `connect-src 'none'` CSP, interactive controls, prompt engineering audit logs, and an automated submission packager. | `index.html`, `prompts.md`, `build_zip.py`, 5 HTML apps in `apps/` | [Project 2 README](Week-1/Project-2_Thinking_in_HTML/README.md) |

---

## Week 2 — Project Specifications & Security Blueprints

Week 2 organizes **17 project blueprints** across 4 domains (each with detailed scope, architecture, threat defenses, and verification checklists):

- **Section A — Offline Web Tools:** `PDF Studio`, `Form Photo Fixer`, `Resume Builder`, `CBT Mock Test Engine`, `Scribbly Notes`
- **Section B — Phone Apps & Games:** `Reel Monster` (Android), `Bill Book` (Offline POS + NPCI UPI QR), `Auto Rally` (HTML5 Canvas Racer)
- **Section C — Chrome Extensions (Manifest V3):** `YouTube Focus Board`, `Job Clipper`, `Circle to Fix`, `Chat Saver`, `Style Spy`, `Tab Goblin`
- **Section D — Video, Skills & Design:** `One-Minute Reel Cut`, `Your Own Skill` (`SKILL.md`), `Same Page, New Design`

See [Week-2/README.md](Week-2/README.md) for the complete table and links to every project README.

---

## Security & Offline-First Standards

Every project follows [SECURITY_FRAMEWORK.md](SECURITY_FRAMEWORK.md):
- **Zero External Egress:** Standalone HTML apps enforce `<meta http-equiv="Content-Security-Policy" content="... connect-src 'none'; ...">` and bundle zero external CDN scripts.
- **Input & Serialization Safety:** CSV formula-injection neutralization, prototype-pollution guards on JSON parsing, and `textContent` DOM encoding.
- **Pre-Flight PII & Secret Scrubbing:** `scrub_sources.py` screens source documents for credentials, API keys, PII, and prompt-injection patterns before ingestion.

---

## Quick Start (Week 1)

### 1. Run Project 1 (Source-Grounded Notebook)
```bash
cd Week-1/Project-1_Source_Grounded_Notebook
pip install -r requirements.txt
python run_project1.py
```
To regenerate the NotebookLM PDF sourcebooks locally (excluded from Git):
```bash
python generate_uploadable_notebooks.py
```

### 2. Run Project 2 (Thinking in HTML)
Open `Week-1/Project-2_Thinking_in_HTML/index.html` directly in any modern browser (works completely offline), or package the submission ZIP locally:
```bash
cd Week-1/Project-2_Thinking_in_HTML
python build_zip.py
```
