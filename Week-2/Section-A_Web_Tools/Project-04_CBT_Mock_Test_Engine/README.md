# Project 4: CBT Mock Test Engine (Section A – Web Tools)
**Difficulty:** Tough | **Type:** Offline In-Browser Web Application
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Students preparing for major competitive computer-based examinations (JEE, NEET, GATE, CAT, UPSC CSAT) often practice exclusively from PDFs, leaving them unprepared for the interface pressure, split timers, and question palettes of real CBT platforms.
**CBT Mock Test Engine** is an offline, authentic examination simulator capable of running any question set from simple JSON/CSV files with full timer persistence, section scoring, and in-depth performance analytics.

---

## 2. Core Functional Requirements
1. **Dynamic Question Paper Loader:**
   - Ingest custom question sets formatted in JSON or CSV.
   - Support for rich question text, code snippets, multiple-choice options, and diagrams.
2. **Synchronized Countdown Timer & Auto-Submit:**
   - Accurate second-by-second countdown with visual warnings (turns amber at 10m, red at 2m).
   - Automatic paper submission and locking once the timer reaches `00:00:00`.
3. **Interactive 4-State Question Palette:**
   - Color-coded question status indicators:
     - *Green:* Answered
     - *Red:* Unanswered / Visited
     - *Purple:* Marked for Review
     - *Grey:* Not Visited
4. **Mark for Review & Clear Response:**
   - Flag uncertain questions for later review with quick-jump navigation from the palette.
5. **Subject Sections with Configurable Marking Schemes:**
   - Multi-subject tabs (e.g. Physics, Chemistry, Mathematics).
   - Customizable marking rules (e.g., `+4` for correct, `-1` for incorrect, `0` for unattempted).
6. **Detailed Result & Analytics Dashboard:**
   - Final score breakdown, accuracy percentage, time spent per question, and topic-wise strength analysis.

---

## 3. Security & Anti-Cheat Defensive Architecture

### 3.1 Mid-Test State Persistence & Anti-Tamper Checksum
- **The Problem:** In real tests, accidental page reloads, browser crashes, or student attempts to inspect `localStorage` to change answers or reset the timer must be defended against.
- **Defensive Mechanism:**
  - Auto-save full session state (current question, answers, review flags, elapsed seconds) to `localStorage` on every click.
  - Compute a client-side SHA-256 HMAC checksum on the state payload using a session-generated salt.
  - On page reload, verify the checksum before restoring state. If tampered with, flag test integrity warning.

### 3.2 Question Schema Validation
- Defend against malformed or malicious question files using strict schema validation:
  - Reject questions with missing keys, negative timer limits, or script injection tags (`<script>`).
  - Sanitize MathJax/LaTeX expressions safely.

### 3.3 Zero-Egress Network Blackout
- Content Security Policy prevents any background communication or unauthorized framing.

---

## 4. Verification & "Done When" Checklist
- [ ] **Accidental Reload Survival:** Refreshing the browser mid-test restores every previously answered question and preserves the exact remaining timer countdown.
- [ ] **Hand Calculation Scoring Match:** Calculated test score on a 15-question test exactly matches independent manual scoring.
- [ ] **Zero-Code File Ingestion:** Loading a completely new question paper JSON/CSV file executes instantly with zero application code modifications.

