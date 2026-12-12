# Project 17: Same Page, New Design (Section D – Video, Skills and Design)
**Difficulty:** Medium | **Type:** Controlled Frontend Design & UX Architecture Case Study
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Asking AI for a website without structured design guidance usually yields generic, uninspired pages that look indistinguishable from countless AI-generated mockups. 
**Same Page, New Design** is an empirical design challenge: build a plain, baseline web page (`before.html`) without design assistance, then redesign it into a polished, professional experience (`after.html`) while keeping the **verbatim words 100% identical**.

---

## 2. Core Functional Requirements
1. **Step 1: Baseline Generation (`before.html`):**
   - Create a simple, functional page for a realistic project (e.g. *TECHNOVA 2026 College Fest*, *Chai & Co. Artisan Café*, or *Bright Path Classes*).
   - Use default semantic HTML elements with no design frameworks, unstyled tables/lists, and basic blue links.
2. **Step 2: Design Framework & Critique:**
   - Apply a comprehensive UI/UX design audit:
     - Establish an 8-point spatial rhythm grid.
     - Select an intentional color palette with WCAG AAA contrast ratios.
     - Choose a modern font pairing (e.g., editorial serif header + modern geometric sans body).
     - Incorporate subtle micro-interactions, responsive flex/grid cards, and visual hierarchy.
3. **Step 3: Polished Redesign (`after.html`):**
   - Re-code the page applying the design principles.
   - **Crucial Rule:** Every heading, subtitle, price, button text, and paragraph must match `before.html` verbatim.
4. **Design Audit & Retrospective Documentation:**
   - Explicitly document 3+ architectural design decisions and explain the cognitive/usability rationale behind each.

---

## 3. Security, Performance & Accessibility Architecture

### 3.1 Zero CDN Script Leaks
- All styling is self-contained within embedded CSS.
- Zero untrusted third-party JavaScript trackers, web fonts, or CDN dependencies.

### 3.2 WCAG 2.1 AA Accessibility Standards
- Contrast ratio between text and background exceeds 4.5:1 for normal text and 3:1 for large text.
- Fully accessible keyboard navigation (`:focus-visible` ring indicators).
- Semantic HTML tags (`<header>`, `<main>`, `<article>`, `<nav>`).

---

## 4. Verification & "Done When" Checklist
- [ ] **Dual Artifact Deliverable:** Both `before.html` and `after.html` exist in the project directory.
- [ ] **Verbatim Text Match:** An automated text comparison (`diff`) confirms all visible words in both pages are 100% identical.
- [ ] **Mobile Responsiveness:** The redesign renders with zero horizontal overflow on small mobile screens (<375px).
- [ ] **Documented Design Rationale:** Documentation clearly articulates at least 3 distinct design transformations and their UX impact.

