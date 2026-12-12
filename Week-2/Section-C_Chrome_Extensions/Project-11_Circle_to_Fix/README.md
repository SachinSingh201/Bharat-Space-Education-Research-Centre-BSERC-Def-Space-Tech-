# Project 11: Circle to Fix (Section C – Chrome Extensions)
**Difficulty:** Tough | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
When pair programming with an AI coding agent, communicating frontend layout bugs through text is tedious and ambiguous (*"the second button inside the card, no, the other one"*).
**Circle to Fix** is an on-screen visual annotation extension: press a shortcut, draw a circle or box around the broken UI element, type a quick note, and get a rich, structured prompt copied to your clipboard complete with HTML tags, CSS selectors, styles, bounding coordinates, and a screenshot.

---

## 2. Core Functional Requirements
1. **Keyboard Shortcut Trigger:**
   - Shortcut (e.g. `Alt+C` or `Ctrl+Shift+X`) activates full-screen drawing mode over the current tab.
2. **Interactive Drawing Overlay:**
   - Vector canvas overlay allowing the user to draw freehand circles, rectangles, or arrows around the problematic UI element.
3. **Automated DOM Element Inspection:**
   - Detects the exact DOM node positioned beneath the center of the user's drawing using `document.elementFromPoint()`.
   - Extracts tag name, id, CSS class list, computed dimensions, and outer HTML snippet.
4. **Viewport Screenshot Capture:**
   - Captures the active viewport using `chrome.tabs.captureVisibleTab()`.
5. **Note Modal & 1-Click Prompt Builder:**
   - Floating note input modal for user commentary (e.g., *"Text overflows on mobile"*).
   - Copies an AI-ready prompt directly to clipboard:
     ```markdown
     ### Bug Report & Fix Request
     - Target Element: `<button class="buy-btn">`
     - CSS Selector: `.card > .pricing > button.buy-btn`
     - Computed Box: { width: 140px, height: 42px }
     - Issue: Text overflows on mobile viewport.
     - Code Snippet:
       ```html
       <button class="buy-btn">₹299 Buy</button>
       ```
     - Visual Screenshot: [attached base64]
     ```

---

## 3. Security Architecture & Threat Defenses

### 3.1 Zero-Cloud Privacy Guarantee
- The extension communicates with **ZERO external servers**.
- All screenshot encoding and DOM traversal occur strictly inside the browser tab context.

### 3.2 Sensitive Data Redaction from Inspected DOM
- Before serializing the captured HTML snippet, the extension scrubs:
  - Values of `<input type="password">`
  - Credit card number patterns
  - Authorization headers / token attributes (`data-token`, `data-auth`, `session_id`)

---

## 4. Verification & "Done When" Checklist
- [ ] **Multi-Site Compatibility:** Operates smoothly on 5 different websites with varied styling frameworks.
- [ ] **Rich Prompt Context:** Copied prompt reliably includes clean DOM selectors, code snippet, screenshot payload, and developer notes.
- [ ] **Real Bug Fix:** Successfully used to report and fix an actual frontend styling defect in one of your other projects.
- [ ] **Zero Data Exfiltration:** Verified with network inspection: 0 network requests dispatched during capture.

