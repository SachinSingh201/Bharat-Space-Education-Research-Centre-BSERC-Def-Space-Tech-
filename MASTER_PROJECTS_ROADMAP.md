# BSERC 2-Week Projects: Master Development Roadmap & Project Blueprint
**Bharat Space Education Research Centre (BSERC) – GenAI Internship**
**Instructor:** Karan Bagul | **Architecture & Security Lead:** Antigravity AI

---

## Executive Overview

This master document details the complete end-to-end implementation and security architecture for the 2-week BSERC GenAI Internship curriculum. All projects are organized under this repository root, partitioned into isolated project folders with zero cross-project pollution, dedicated test suites, and enterprise-grade client-side security controls.

---

## High-Level Project Directory Structure

```text
├── README.md                            # Repository overview & quick-start guide
├── SECURITY_FRAMEWORK.md                # Unified Security & Defensive Coding Standard
├── MASTER_PROJECTS_ROADMAP.md           # This master architecture and tracking roadmap
│
├── Week-1/
│   ├── README.md                        # Week 1 overview and run instructions
│   ├── Project-1_Source_Grounded_Notebook/
│   │   ├── README.md                    # Setup, track selection, local run instructions, portal text
│   │   ├── HOW_TO_UPLOAD_AND_SHARE_NOTEBOOK.md # Step-by-step NotebookLM and Colab share guide
│   │   ├── requirements.txt             # Isolated dependencies (pypdf, beautifulsoup4, tabulate, reportlab, nbformat)
│   │   ├── run_project1.py              # One-click verification & web UI launcher
│   │   ├── verify_grounding.py          # Automated citation verifier (10/10 verified PASS)
│   │   ├── generate_uploadable_notebooks.py # Local PDF & Google Colab notebook compiler
│   │   ├── BSERC_Spacecraft_Dynamics_Grounded_Notebook.ipynb # Google Colab interactive notebook
│   │   ├── index.html                   # Offline research notebook web application
│   │   ├── sources/                     # 6 Curated authoritative Markdown source modules
│   │   ├── outputs/                     # Study guide, quiz JSON, flashcards, mindmap, audio script, Hindi
│   │   ├── security/                    # Regex PII/secret scrubber script
│   │   └── test_prompts/                # Grounding verification & off-topic refusal test logs
│   │
│   └── Project-2_Thinking_in_HTML/
│       ├── README.md                    # Multi-effort prompt guide, build checklist, portal form text
│       ├── index.html                   # Flagship human-designed portfolio & interactive application hub
│       ├── prompts.md                   # Chronological log of every prompt across iterations
│       ├── requirements.txt             # Isolated dependencies (requests)
│       ├── build_zip.py                 # Automated packaging & submission size validator (generates local .zip)
│       └── apps/
│           ├── 01_revision_dashboard.html  # Tool 1: Spacecraft Dynamics Revision Dashboard
│           ├── 02_money_explorer.html      # Tool 2: Expense Analytics & Duplicate Auditor
│           ├── 03_solar_orbit_model.html   # Tool 3: Keplerian Orbital Mechanics Simulator
│           ├── 04_decision_helper.html     # Tool 4: Multi-Criteria Live Re-Ranking Tool
│           └── 05_interactive_deck.html    # Tool 5: 10-Slide Autonomous Systems Keynote Deck
│
└── Week-2/
    ├── README.md                        # Week 2 index across Sections A–D
    ├── Section-A_Web_Tools/
    │   ├── Project-01_PDF_Studio/       # 29 offline tools: Organise, Edit, Stamp, Convert, Finish
    │   ├── Project-02_Form_Photo_Fixer/ # Photo & signature processor with KB compression & presets
    │   ├── Project-03_Resume_Builder/   # A4 live preview, 3 distinct layouts, drag sections, PDF
    │   ├── Project-04_CBT_Mock_Test_Engine/ # Real exam CBT simulator with timer, palette & anti-cheat
    │   └── Project-05_Scribbly_Notes/   # Typed notes to organic handwritten notebook with jitter
    │
    ├── Section-B_Phone_Apps_and_Games/
    │   ├── Project-06_Reel_Monster/     # Android floating overlay reel tracker with comedic interventions
    │   ├── Project-07_Bill_Book/        # Small shop POS billing, offline NPCI UPI QR generator
    │   └── Project-08_Auto_Rally/       # Mobile/desktop HTML5 Canvas Indian auto-rickshaw racing game
    │
    ├── Section-C_Chrome_Extensions/
    │   ├── Project-09_YouTube_Focus_Board/ # Distraction blocker, study list, timestamped notes
    │   ├── Project-10_Job_Clipper/      # 1-click job listing scraper, Kanban pipeline, CSV export
    │   ├── Project-11_Circle_to_Fix/    # On-screen drawing overlay, DOM picker, coding prompt builder
    │   ├── Project-12_Chat_Saver/       # AI chat exporter to Markdown and clean PDF
    │   ├── Project-13_Style_Spy/        # Live website palette & font extractor to CSS variables
    │   └── Project-14_Tab_Goblin/       # Tab memory freezer via native discard & session restoration
    │
    └── Section-D_Video_Skills_Design/
        ├── Project-15_One_Minute_Reel_Cut/ # Python/FFmpeg automated vertical reframe & karaoke subs
        ├── Project-16_Your_Own_Skill/   # Custom AGY/Claude Agent Skill (/viva, /resume-roast)
        └── Project-17_Same_Page_New_Design/ # before.html vs after.html with professional design critique
```

---

## Detailed Specifications: Week 1 Projects

### Project 1: Source-Grounded AI Notebook
- **Platform:** Gemini Notebook (formerly NotebookLM - `notebook.google.com`).
- **Core Goal:** Build an AI research notebook grounded strictly on 5–10 trusted sources across at least 3 distinct formats (PDF, Web, YouTube, Docs), proving answers with exact line citations (`[1]`, `[2]`), and exercising every Studio panel feature.
- **Track Options:**
  1. *Teachers:* Teaching kit for one chapter (textbook chapter, syllabus, teacher's notes, lecture video).
  2. *Students:* Exam kit for a difficult chapter (textbook, class notes, past year papers, recorded lecture).
  3. *Working Professionals:* Expert kit for a technical tool (official documentation, help guides, architecture videos).
  4. *Researchers:* Synthesis map of 6–10 research papers (primary papers, 1 survey/review article, 1 conference talk).
- **Mandatory Feature Exercises:**
  - **Feed it:** Ingest multi-format sources; test automated Web discovery; toggle sources on/off and observe output drift.
  - **Ask it:** Query citations; verify citation against source text; configure chat goal and personality style; test off-topic questions (notebook must explicitly refuse or indicate lack of source coverage).
  - **Studio Panel:** Generate Audio Overview (2 formats + join conversation), Video Overview (narrated slides), Mind Map, Study Guide Reports, Flashcards, Scored Quiz, Infographic, and Slide Deck.
  - **Localization:** Generate at least one high-quality output in a mother tongue (e.g., Hindi, Tamil, Marathi, Bengali).
  - **Peer Review:** Share access link with a peer and capture their validation query.
- **Security & Data Governance Protections:**
  - Automated pre-flight PII/Secret scrubbing script (`scrub_sources.py`) removing API tokens, private phone numbers, and credentials before source ingestion.
  - Verification checklist ensuring no proprietary/secret company data is submitted.
  - Hallucination / Grounding verification script comparing response assertions directly against parsed source text.

---

### Project 2: Thinking in HTML (Single-File Interactive Tools)
- **Target Deliverable:** Build at least 3 (or all 5) standalone, single-file interactive web pages (`.html`) featuring 5+ reactive user controls (sliders, filters, buttons, toggles), tested and responsive across both desktop and mobile viewports.
- **The 5 Web Applications:**
  1. `01_revision_dashboard.html`: Topic checklist with progress bar, countdown timer to exam date, flip-cards for active recall, scored interactive quiz with instant feedback.
  2. `02_money_explorer.html`: Expense distribution chart by category, duplicate payment detector with confirmation modal, interactive monthly savings target slider, dynamic date/amount filtering.
  3. `03_solar_orbit_model.html`: Interactive 2D/3D physics canvas simulating orbital mechanics, planet speed/mass sliders, pause/play, path traces, zoom and pan controls.
  4. `04_decision_helper.html`: Weighted Multi-Criteria Decision Analysis (MCDA) tool evaluating 3–5 options (e.g., job offers, laptops, colleges) with live re-ranking sliders and sensitivity toggles.
  5. `05_interactive_deck.html`: Keyboard-driven 10-slide presentation deck (Left/Right arrows, Space, touch swipe), fullscreen toggle, embedded reactive SVG chart, and concluding interactive comprehension quiz.
- **Prompt Engineering & Iteration Requirement:**
  - Complete prompt audit logged in `prompts.md` using the 4-part framework: **Who** (target persona), **What** (required visuals/data), **Do** (5+ controls), **Rules** (single file, mobile responsive, zero dependencies, sample data).
  - Multi-effort benchmarking: Compare model responses across Low, Medium, and High reasoning effort.
- **Security & Privacy Defenses:**
  - Offline-first: Zero CDN references. All fonts, styles, and vector icons embedded directly.
  - Strict Content Security Policy (`connect-src 'none'`) preventing exfiltration of sample data.
  - Sanitization of user input fields preventing DOM XSS.

---

## Detailed Specifications: Week 2 Projects

Week 2 demands building tools across 4 categories (minimum 2 from each section, or all 17). Every project is designed with offline-first capabilities, complete specifications, and protective security controls.

### Section A: Web Tools (Offline In-Browser)

#### Project 1: PDF Studio (Tough)
- **Scope:** Complete 29-tool client-side PDF manipulation suite running 100% offline via `pdf-lib` and `pdf.js`.
- **5 Tool Groups:**
  1. *Organise:* Merge, Split, Reorder, Rotate (90°/180°), Delete, Duplicate, Extract pages, Insert blank page, Crop bounding box.
  2. *Edit:* Add text, Add image stamp, Highlight, Freehand draw, Geometric shapes, Whiteout rectangle, Redact (permanent stream purge), Draw/Type digital signature, Fill PDF forms.
  3. *Stamp:* Watermark (diagonal text/opacity), Dynamic page numbering (`Page X of Y`), Header and footer stamps, ISO Date stamp.
  4. *Convert:* Multi-image (PNG/JPEG) to PDF, PDF page extraction to images, PDF text extraction.
  5. *Finish:* PDF compression (downsampling images & stripping unused objects), Edit document metadata (title, author), Remove all metadata, Side-by-side visual PDF comparison.
- **Done When:** Edits a 50-page PDF with Wi-Fi off; saved PDF opens flawlessly in Adobe Acrobat/Chrome; true redaction verified (redacted text cannot be selected or searched); compression displays before/after byte count.
- **Security Defenses:** Pure client-side WebAssembly/JS execution; true vector/stream redaction (purging underlying `TJ`/`Tj` content tokens rather than superficial black overlays); malicious PDF script execution disabled (`disableScripting: true`); memory protection against PDF decompression bombs.

#### Project 2: Form Photo Fixer (Medium)
- **Scope:** One-step photo and signature optimization utility for government, exam, and job portals (UPSC, SSC, GATE, Passport).
- **Features:** Dual upload for photo & signature; 3+ verified official presets (dimensions in cm/px, DPI, minimum and maximum KB limits); interactive circular/rectangular face alignment guide; iterative binary search JPEG compression algorithm targeting exact KB ceilings without blurriness; custom preset creator; instant dual download.
- **Security Defenses:** Client-side HTML5 canvas processing ensures photos never leave the user's laptop; EXIF metadata, GPS coordinates, and camera device serials are completely scrubbed during canvas redraw; file magic-byte validation prevents arbitrary file execution.

#### Project 3: Resume Builder (Medium)
- **Scope:** Clean A4 resume designer with dynamic live preview, 3 distinct design themes (Modern Tech, Classic Executive, Minimalist Creative), drag-and-drop section reordering, JSON profile import/export, and print-accurate PDF generation.
- **Done When:** Multi-page resumes break cleanly across A4 page boundaries without slicing text lines; exported PDF retains selectable, machine-readable text; JSON backup restores state completely; fully functional in airplane mode.
- **Security Defenses:** Prototype pollution defense during JSON import; strict DOM sanitization of rich-text inputs to block XSS; zero telemetry.

#### Project 4: CBT Mock Test Engine (Tough)
- **Scope:** High-fidelity Computer-Based Test (CBT) simulator mirroring official exam environments (JEE, NTA, GATE).
- **Features:** Ingests question papers from JSON/CSV files; countdown timer with auto-submit; 4-state question palette (Answered, Unanswered, Marked for Review, Not Visited); multi-subject tabs (e.g., Physics, Chemistry, Math); configurable positive and negative marking schemes (+4, -1); result analytics dashboard showing score, accuracy %, and time spent per question; full state preservation across accidental browser refresh.
- **Security Defenses:** SHA-256 HMAC anti-tamper checksums on timer and answer state stored in `localStorage` to prevent client-side score modification; strict input schema validation; CSP preventing external API egress.

#### Project 5: Scribbly Notes (Medium)
- **Scope:** Typed notes to realistic handwritten aesthetic converter with organic variations.
- **Features:** Live dual-pane editor (Markdown/plain text to notebook canvas); 3 distinct cursive/handwritten font styles; selectable ink colors (ballpoint blue, gel black, fountain pen blue-black); realistic notebook paper backgrounds (ruled, square grid, blank with red margin); natural variation engine (subtle pseudo-random jitter in character baseline, line slant, word spacing, and pen pressure); smart line-wrapping and multi-page flow; high-res PNG and PDF export.
- **Security Defenses:** Offline font bundling; memory capping on canvas export buffers to avoid memory crashes on large multi-page notes; input sanitization.

---

### Section B: Phone Apps & Games

#### Project 6: Reel Monster (Android - Medium / Tough)
- **Scope:** Android application featuring a floating pet monster bubble (`SYSTEM_ALERT_WINDOW`) that hovers over Instagram Reels and YouTube Shorts, counting scroll consumption and presenting escalating humorous interventions.
- **Levels:** Level 1 (Manual tap counter on bubble) + Level 2 (Automated detection of reel change via scoped accessibility / UI hierarchy inspection).
- **Features:** Escalating mood animations and comedic remarks ("Yum! Your evening tastes great", "Burp. Your homework says hi"); in-app dashboard displaying today's reel count, minutes lost, and 7-day trend bar graph; persistence across device restarts via `BroadcastReceiver` (`BOOT_COMPLETED`).
- **Security Defenses:** Zero `INTERNET` permission in `AndroidManifest.xml` (guaranteeing private device-only operation); strict accessibility event scoping restricted exclusively to target packages (`com.instagram.android`, `com.google.android.youtube`); zero capture of passwords, keyboard input, or private chats; encrypted local storage for usage statistics.

#### Project 7: Bill Book (Medium)
- **Scope:** Offline Point of Sale (POS) and invoice generation app designed for small retail shops and vendors.
- **Features:** Shop profile setup (store name, GSTIN, UPI ID); item inventory catalog with quick-add price list; invoice generation with quantity, itemized discount %, and GST calculation; dynamic offline UPI QR code generator adhering strictly to NPCI standards (`upi://pay?pa=...&pn=...&am=...&cu=INR`); instant bill sharing as styled image or PDF via WhatsApp Web / Web Share API; historical billing ledger and daily revenue summary.
- **Security Defenses:** Strict regex validation of UPI VPA addresses (`^[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}$`); amount clamping to exactly 2 decimals to prevent payment spoofing or rounding attacks; local ACID SQLite/IndexedDB transactional consistency to prevent phantom receipts.

#### Project 8: Auto Rally (Tough)
- **Scope:** Responsive 2.5D retro auto-rickshaw racing game built on HTML5 Canvas, playable across desktop keyboards (Arrows/WASD) and mobile touch screens (virtual touch steering / tap zones).
- **Features:** Looping track with dynamic curve rendering; interactive road hazards (potholes, traffic, barricades, stray cows), collectible rupee coins, and chai nitro boost power-up; 3-lap racing mode with precision split timer; local high-score table persisting across reloads; Web Audio synthesized sound effects (engine rumble, honk, coin chime) with instant mute toggle.
- **Security Defenses:** Web Audio API initialized solely on user interaction to comply with browser autoplay security policies; anti-tamper score hash stored in local storage; sandboxed frame execution with no external telemetry.

---

### Section C: Chrome Extensions (Manifest V3)

#### Project 9: YouTube Focus Board (Medium)
- **Scope:** Manifest V3 extension transforming YouTube from an addictive feed into a distraction-free study terminal.
- **Features:** Granular toggle switches to hide Shorts shelf, sidebar recommendations, and comment sections; dedicated persistent "Study List" drawer; timestamped note-taking panel (clicking a note automatically seeks `video.currentTime` to that exact second); daily watch-time tracking; "Why are you here?" mindful focus gate requiring study intention input to unlock 60 minutes of viewing.
- **Security Defenses:** Scoped host permissions limited strictly to `*://*.youtube.com/*`; debounce throttled `MutationObserver` preventing CPU exhaustion; strict Manifest V3 compliance with zero remote code execution.

#### Project 10: Job Clipper (Medium)
- **Scope:** 1-click job and internship bookmarking extension that captures role, company, URL, and deadline into a visual application tracking pipeline.
- **Features:** Single-click DOM scraper for major platforms (LinkedIn, Indeed, Internshala) with instant fallback manual edit form; visual Kanban board (Saved, Applied, Interview, Offer/Result) with drag-and-drop status changes; background deadline reminder notifications using `chrome.alarms`; full-text search; CSV data export.
- **Security Defenses:** CSV formula injection protection (neutralizing `=`, `+`, `-`, `@` characters); DOM sanitization of scraped text before insertion into popup; strict `chrome.storage.local` sandbox.

#### Project 11: Circle to Fix (Tough)
- **Scope:** On-screen visual bug annotation extension for developers communicating with AI coding agents.
- **Features:** Keyboard shortcut trigger (e.g. `Alt+C`) activating a canvas drawing overlay; tools to draw circles, bounding boxes, and arrows over bug areas; automatic underlying DOM element detection via `document.elementFromPoint()`; viewport screenshot capture via `chrome.tabs.captureVisibleTab`; developer note modal; 1-click clipboard prompt generator bundling element tag, classes, bounding rect coordinates, outer HTML snippet, user note, and base64 screenshot payload.
- **Security Defenses:** Client-side screenshot processing with zero server dispatch; automated redacting/filtering of sensitive HTML attributes (values of `input[type="password"]`, `data-auth`, `credit-card`) before prompt generation.

#### Project 12: Chat Saver (Medium)
- **Scope:** Universal AI chat archiver exporting conversations from ChatGPT, Claude, and Gemini into clean GitHub Flavored Markdown and formatted PDF files.
- **Features:** Multi-platform parser identifying user vs. assistant turn boundaries; option to export entire conversation or select specific message ranges; full fidelity retention of markdown headings, ordered/unordered lists, LaTeX formulas, and syntax-highlighted code blocks; automatic document naming based on conversation thread title.
- **Security Defenses:** DOM tree parsing without accessing browser authentication cookies or bearer tokens; filename sanitization blocking path traversal (`../`) and illegal OS filename characters; safe PDF compilation via client-side print stylesheets.

#### Project 13: Style Spy (Medium)
- **Scope:** Real-time design system inspection tool extracting brand color palettes and typography rules from any web page.
- **Features:** Scans computed styles of visible DOM elements; aggregates color palette ranked by frequency of use with contrast compliance badges; extracts typography kit (font families, font weights, line heights, font size scales); 1-click clipboard copy of hex codes and font stacks; custom named style kit saver; export kit as ready-to-use CSS Variables (`:root { ... }`).
- **Security Defenses:** CSS variable value sanitization to prevent CSS injection exploits; passive read-only traversal via `window.getComputedStyle()`.

#### Project 14: Tab Goblin (Medium)
- **Scope:** Interactive memory-saving tab manager featuring a living goblin avatar whose mood reflects browser tab bloat.
- **Features:** Real-time open tab counter with expressive avatar states (relaxed, anxious, overwhelmed); tab list sorted chronologically by last accessed timestamp; memory hibernation: suspends inactive tabs via Chrome's native `chrome.tabs.discard()` API without losing tab URL or navigation history; protected "Keep List" whitelist for pinned or critical tabs; session snapshot save and restore.
- **Security Defenses:** Smart discard safeguards: prevents discarding tabs with active audio playback (`tab.audible`), unsaved form inputs, or pinned tabs; scoped permissions limited to `tabs` and `storage`.

---

### Section D: Video, Skills & Design

#### Project 15: One-Minute Reel Cut (Tough)
- **Scope:** Automated Python & FFmpeg command-line video editing pipeline converting 5-minute raw talking-head footage into a polished 60-second vertical 9:16 short.
- **Features:** Audio silence and hesitation detection via FFmpeg `silencedetect` and speech-to-text; filler word trimming ("um", "uh", "basically"); smart face-tracking 9:16 vertical crop keeping the speaker centered; dynamic word-by-word highlighted karaoke subtitles; opening title card and smooth audio in/out crossfades; interactive visual edit decision list (EDL) preview before final render.
- **Security Defenses:** Command injection protection: strict execution of FFmpeg binaries via `subprocess.run(["ffmpeg", ...], shell=False)` with validated arguments; temporary file sandboxing; disk space and timeout quotas preventing resource exhaustion.

#### Project 16: Your Own Skill (Medium)
- **Scope:** Specification, creation, and verification of an autonomous AI Agent Skill conforming to official AGY / Claude skill format (`SKILL.md` with YAML frontmatter, execution workflows, and prompt templates).
- **Skill Implementations Provided:**
  1. `/viva`: Interactive viva examiner that ingests lecture notes/papers and conducts a 5-question Socratic oral exam, evaluating depth, providing constructive feedback, and assigning a 5-point score.
  2. `/resume-roast`: Hard-hitting, ATS-focused resume critic benchmarking resumes against specific job descriptions to surface vague bullets, missing keywords, and formatting flaws.
  3. `/one-page-revision`: High-density synthesis engine distilling long textbook chapters into structured, single-page revision cheat sheets.
- **Done When:** Runs in a fresh isolated session; tested across 3 diverse real-world documents; benchmarked against unguided baseline prompts.
- **Security Defenses:** Prompt injection sanitization in document inputs; context token guardrails preventing buffer overruns.

#### Project 17: Same Page, New Design (Medium)
- **Scope:** Controlled A/B UI/UX design transformation demonstrating the power of structured design thinking without changing copy.
- **Features:**
  - *Step 1:* `before.html` – Unstyled, plain semantic HTML page for a college fest or café without design frameworks.
  - *Step 2:* Design audit and critique applying modern UI principles (typographic hierarchy, 8pt spatial grid, intentional color palettes, micro-interactions, responsive flex/grid layouts).
  - *Step 3:* `after.html` – Redesigned page retaining 100% identical copy while delivering an aesthetically exceptional, mobile-first experience.
  - Comprehensive design justification log naming 3+ structural design changes and empirical user-impact rationale.
- **Security Defenses:** Pure standalone CSS/HTML with zero external script CDNs; full WCAG 2.1 AA accessibility and contrast compliance.

---

## Unified Verification & Submission Checklist

| Deliverable | Verification Standard | Security & Safety Check |
| :--- | :--- | :--- |
| **Week 1 – Project 1** | Public viewable Gemini Notebook link tested in incognito window | Zero PII or private keys in uploaded sources; verified source citations. |
| **Week 1 – Project 2** | `YourName_Project2.zip` under 10MB with 3+ HTML files & `prompts.md` | Wi-Fi off test passed; `connect-src 'none'` CSP in all HTML files. |
| **Week 2 – Section A** | All 5 web tools operational locally in browser | True redaction confirmed; zero server uploads; EXIF metadata stripped. |
| **Week 2 – Section B** | APK / Canvas game runnable in flight mode | No unnecessary permissions; NPCI UPI QR verification; offline state persistence. |
| **Week 2 – Section C** | Manifest V3 Chrome extensions loaded unpacked | No remote scripts; minimal permissions; CSV formula injection neutralized. |
| **Week 2 – Section D** | Video cut script, custom skill & before/after redesign | FFmpeg shell injection defense; verbatim copy match in redesign. |

