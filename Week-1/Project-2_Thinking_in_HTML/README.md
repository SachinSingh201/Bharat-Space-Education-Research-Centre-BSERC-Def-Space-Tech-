# Project 2: Thinking in HTML (Single-File Interactive Tools Suite)
**BSERC GenAI Internship – Week 1 Project 2**  
**Design & Engineering Standard:** Human-Engineered, Senior UI/UX Architectural Benchmark  
**Deliverable Format:** Standalone Single-File Web Applications (`.html`) + Submission ZIP Archive (`Project2_Thinking_in_HTML.zip`, generated locally)

---

## 1. Project Overview & Problem Statement
Standard AI interactions generate long, static text responses that are easily forgotten. Testing an alternate numerical scenario or exploring sensitivity parameters requires re-prompting from scratch.
**The Solution:** Engineer self-contained, interactive single-file HTML applications with reactive user interfaces (sliders, live charts, canvas animators, calculators) that function 100% offline with zero external CDN dependencies.

---

## 2. Directory Structure & Key Deliverables

```text
Project-2_Thinking_in_HTML/
├── README.md                                # This documentation & compliance guide
├── index.html                               # Flagship Portfolio Portal & Application Directory
├── prompts.md                               # Complete 4-part prompt engineering log across all iterations
├── requirements.txt                         # Isolated requirements (requests)
├── build_zip.py                             # Automated packaging and submission compliance validator (outputs local .zip)
│
└── apps/                                    # All 5 Verified Single-File HTML Applications
    ├── 01_revision_dashboard.html           # Spacecraft Dynamics Revision & Teaching Dashboard
    ├── 02_money_explorer.html               # Personal Finance Ledger & Duplicate Payment Auditor
    ├── 03_solar_orbit_model.html            # Keplerian Orbital Mechanics & Celestial Gravity Simulator
    ├── 04_decision_helper.html              # Multi-Criteria Decision Matrix (MCDA) & Trade Study Engine
    └── 05_interactive_deck.html             # Autonomous Deep-Space Systems Interactive Keynote Deck
```

---

## 3. The 5 Implemented Applications

| Tool | Application Title | Core Features | Interactive Controls (5+ Each) |
| :--- | :--- | :--- | :--- |
| **01** | **[Spacecraft Dynamics Revision Dashboard](apps/01_revision_dashboard.html)** | Topic competency checklist, live exam countdown timer, 3D flip-cards, and a 5-question verified scored exam with explanations. | Target date picker, topic module filters, checkbox progress calculator, flashcard 3D flip, quiz answer radios, session reset button. |
| **02** | **[Personal Finance Explorer & Duplicate Auditor](apps/02_money_explorer.html)** | Category expenditure breakdown, verified sample transactions ledger, interactive compound savings target slider, and automated duplicate payment detection. | Category filter pills, text search, savings slider (₹1k-₹60k), duplicate dismiss/purge modal, add transaction modal, formula-safe CSV export. |
| **03** | **[Orbital Mechanics Canvas Simulator](apps/03_solar_orbit_model.html)** | HTML5 2D Canvas Keplerian simulation with Verlet velocity integration, interactive prograde/retrograde delta-v burns, orbital eccentricity, and live telemetry. | Simulation speed slider, central gravity slider, prograde (+15%) burn, retrograde (-15%) burn, body focus selector, zoom in/out, trails toggle. |
| **04** | **[Decision Matrix & Trade Study Engine](apps/04_decision_helper.html)** | Simple Additive Weighting (SAW) matrix evaluating aerospace fellowships with auto-normalizing weights (100% sum), live rank cards, and mathematical sensitivity analysis. | 4 criterion weight sliders, candidate rating number steppers, sensitivity delta calculator, add alternative option, JSON export. |
| **05** | **[Autonomous Deep-Space Systems Keynote](apps/05_interactive_deck.html)** | 10-slide technical briefing on autonomous deep space guidance with keyboard navigation, dynamic SVG metric bar chart, and integrated knowledge check quiz. | Next/Previous slide buttons, keyboard arrow/space navigation, slide drawer index modal, fullscreen toggle (`F`), chart metric tabs, quiz selectors. |

---

## 4. Security & Privacy Defensive Architecture

1. **Zero External Network Egress:**  
   Every single HTML file strictly enforces an offline Content Security Policy:
   ```html
   <meta http-equiv="Content-Security-Policy" content="default-src 'self' 'unsafe-inline' data:; connect-src 'none'; object-src 'none';">
   ```
   Ensures that student data, finance records, and personal notes are never exfiltrated to third-party tracking or cloud endpoints.
2. **Formula Injection Sanitization (CSV Export):**  
   In `02_money_explorer.html`, all fields exported to CSV starting with formula characters (`=`, `+`, `-`, `@`, `\t`, `\r`) are automatically prefixed with a single quote (`'`), neutralizing spreadsheet remote code execution exploits.
3. **Prototype Pollution Guard:**  
   JSON state parsers reject `__proto__`, `constructor`, and `prototype` tokens.
4. **Context-Aware DOM Encoding:**  
   All dynamic user inputs are safely escaped via `textContent` to eliminate stored and DOM-based Cross-Site Scripting (XSS).

---

## 5. How to Build & Verify the Submission ZIP Package

To rebuild or re-validate the submission package:

```bash
pip install -r requirements.txt
python build_zip.py "Project2_Thinking_in_HTML.zip"
```

The script will:
- Check that all required HTML files and `prompts.md` exist.
- Verify that uncompressed and compressed file sizes are well beneath the **10 MB limit** (actual size is **~0.04 MB**).
- Bundle `prompts.md`, `index.html`, and all files in `apps/` into `Project2_Thinking_in_HTML.zip` (excluded from Git via `.gitignore`).

---

## 6. Official BSERC Portal Submission Form Content

When submitting **Project 2** on `ai.bserc.org/projects`:

### Section 4: Project Description
- **Objective (404/500 chars):**
  > To engineer a suite of five self-contained, single-file interactive HTML web tools replacing static AI text responses with intuitive, reactive user interfaces. Each application functions completely offline with zero CDN dependencies, incorporates 5+ reactive user controls (sliders, dynamic filters, canvas animators), and executes verified mathematical logic across desktop and mobile devices.
- **Methodology / Approach (455/500 chars):**
  > Guided an AI coding agent using a 4-part prompt framework (Who, What, Do, Rules) across Low, Medium, and High reasoning effort benchmarks, iterating through 3+ refinement rounds. Engineered client-side security with a strict 'connect-src none' Content Security Policy, prototype-pollution defenses, CSV formula-injection escaping, and HTML5 Canvas physics integration. Logged all prompt iterations in prompts.md.
- **Expected Outcome / Impact (426/500 chars):**
  > Proves that non-technical users and domain experts can leverage generative AI to create production-grade, human-designed interactive tools rather than passive text. Delivers functional educational dashboards, financial duplicate auditors, astrodynamics simulators, and decision-support engines that work securely with Wi-Fi off and zero server data exfiltration.

### Section 8: Document and Link Details
- **Demo / Video / Presentation link:** Leave empty for Project 2.
- **Any other supporting document:** Upload the generated `Project2_Thinking_in_HTML.zip` (~39 KB).
