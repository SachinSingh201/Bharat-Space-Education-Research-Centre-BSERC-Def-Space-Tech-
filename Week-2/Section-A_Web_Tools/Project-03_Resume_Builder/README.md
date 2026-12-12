# Project 3: Resume Builder (Section A – Web Tools)
**Difficulty:** Medium | **Type:** Offline In-Browser Web Application
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Commercial resume builders routinely bait users with "free" forms only to lock PDF downloads behind paywalls at the final step, while harvesting personal resumes on remote databases.
**Resume Builder** is an open-source, local-first A4 resume editor that keeps personal data securely on the applicant's device and generates clean, ATS-compliant, selectable PDFs.

---

## 2. Core Functional Requirements
1. **Dynamic Form with Live A4 Canvas Preview:**
   - Real-time updates as user edits contact info, summary, work history, projects, skills, education, and certifications.
   - Dual-column or single-column layout adhering strictly to international ISO A4 dimensions (210mm x 297mm).
2. **3 Distinct ATS-Compliant Templates:**
   - *Template 1 (Modern Tech):* Clean sans-serif, bold section dividers, skill tag badges, two-column header.
   - *Template 2 (Classic Executive):* Elegant serif typography, formal centered header, timeline indentation.
   - *Template 3 (Minimalist Creative):* Asymmetric sidebar, high-contrast monochrome accent borders.
3. **Drag-and-Drop Section Reordering:**
   - Visual reordering of sections (e.g., moving "Projects" above "Experience" for fresh graduates) via drag handles.
4. **Selectable PDF Export:**
   - High-fidelity export using CSS `@media print` and `@page { size: A4; margin: 0; }` or client-side vector generation.
   - Preserves machine-readable, selectable text for Applicant Tracking Systems (ATS).
5. **State Save & Restore:**
   - Export structured resume data as a JSON file (`resume_profile.json`).
   - Load saved JSON file to restore the entire resume instantly.

---

## 3. Security & Privacy Defensive Architecture

### 3.1 Prototype Pollution Defense in JSON Importer
- Untrusted JSON files containing malicious keys (`__proto__`, `constructor`, `prototype`) can corrupt JavaScript runtime prototypes.
- **Defensive Implementation:** Use a custom JSON reviver and strict schema validation:
  ```javascript
  const cleanData = JSON.parse(jsonText, (key, val) => {
    if (['__proto__', 'constructor', 'prototype'].includes(key)) return undefined;
    return val;
  });
  ```

### 3.2 Stored DOM-based XSS Prevention
- Resume data frequently contains characters like `<`, `>`, `&` in job descriptions.
- **Defensive Implementation:** All user-supplied fields rendered into preview templates are passed through DOM sanitization or assigned strictly using `element.textContent` rather than `innerHTML`.

### 3.3 Zero Server Transmission
- Runs 100% locally with `connect-src 'none'`.

---

## 4. Verification & "Done When" Checklist
- [ ] **Clean 2-Page Break:** Multi-page resumes break gracefully across A4 page boundaries without chopping text lines in half.
- [ ] **Selectable & Searchable Text:** Text in the exported PDF can be selected, copied, and pasted into Notepad without character corruption.
- [ ] **State Restoration:** Loading a previously saved JSON file restores all fields, sections, and custom ordering with 100% accuracy.
- [ ] **Offline Execution:** Tested and operational with Wi-Fi disabled.

