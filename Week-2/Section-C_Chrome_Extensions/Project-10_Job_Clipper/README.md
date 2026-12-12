# Project 10: Job Clipper (Section C – Chrome Extensions)
**Difficulty:** Medium | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Applying to dozens of internships across LinkedIn, Indeed, Internshala, and company career pages often leaves candidates disoriented when recruiters call back.
**Job Clipper** is a Chrome extension that captures role details with a single click, organizes applications into a visual drag-and-drop Kanban board, sends deadline alerts, and exports structured CSV data for spreadsheets.

---

## 2. Core Functional Requirements
1. **1-Click Metadata Scraper:**
   - Detects and extracts Job Role, Company Name, Job URL, and Application Deadline from popular job boards.
2. **Inline Manual Fallback Editor:**
   - Instant edit modal allowing the user to review, correct, or type fields manually if page DOM changes prevent auto-scraping.
3. **Visual Kanban Application Board:**
   - 4 Pipeline stages: **Saved**, **Applied**, **Interview**, **Offer / Result**.
   - Drag-and-drop cards between stages with instant auto-save.
4. **Deadline Reminder Notifications:**
   - Chrome background alarm (`chrome.alarms`) that triggers desktop notifications 24 hours prior to application deadlines.
5. **Full-Text Search & CSV Export:**
   - Filter cards by company or role keyword.
   - 1-click export of entire board to clean CSV.

---

## 3. Security Architecture & Threat Defenses

### 3.1 CSV Injection Mitigation
- **Vulnerability:** Malicious job titles or URLs containing formula triggers (`=cmd|...`, `@`, `+`, `-`) could execute arbitrary commands when opened in Microsoft Excel or Google Sheets.
- **Defensive Mechanism:**
  ```javascript
  function escapeCSVField(str) {
    if (!str) return '""';
    let val = String(str);
    if (/^[=\+\-@\t\r]/.test(val)) val = "'" + val; // Neutralize formula execution
    return `"${val.replace(/"/g, '""')}"`;
  }
  ```

### 3.2 DOM Content Script Isolation
- Use `activeTab` permission so the extension only accesses page DOM when the user explicitly clicks the extension icon.

---

## 4. Verification & "Done When" Checklist
- [ ] **Multi-Site Compatibility:** Successfully scrapes job details across 3 distinct job portals (e.g. LinkedIn, Internshala, Indeed).
- [ ] **Manual Entry Reliability:** In the event of undetected fields, all values can be entered manually and saved without errors.
- [ ] **Deadline Notification:** Scheduled reminder alarm triggers a visible desktop notification at the configured time.
- [ ] **Spreadsheet Validation:** Exported CSV opens cleanly in Microsoft Excel or Google Sheets with proper column alignment.

