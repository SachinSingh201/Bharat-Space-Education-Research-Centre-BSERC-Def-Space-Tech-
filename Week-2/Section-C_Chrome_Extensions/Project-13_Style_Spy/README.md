# Project 13: Style Spy (Section C – Chrome Extensions)
**Difficulty:** Medium | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
When browsing the web, developers and designers often encounter websites with exceptional color palettes and typography. Inspecting individual elements via DevTools to piece together the design system is slow and fragmented.
**Style Spy** is a Chrome extension that extracts the core design DNA of any web page in one click—ranking colors by frequency of use, cataloging typography scales, and exporting ready-to-use CSS Variables (`:root { ... }`).

---

## 2. Core Functional Requirements
1. **Color Palette Frequency Extraction:**
   - Traverses visible DOM elements and extracts `color`, `background-color`, and `border-color`.
   - Normalizes RGB/RGBA to Hex.
   - Ranks colors by surface area / frequency of appearance on the page.
2. **Typography Hierarchy Catalog:**
   - Detects all used font families (e.g. `Inter`, `Lora`, `system-ui`).
   - Identifies font weights (`400`, `600`, `700`) and font size hierarchies across headings and body text.
3. **1-Click Clipboard Copying:**
   - Click any extracted color swatch or font tag to copy its hex code or CSS declaration to the clipboard.
4. **Named Style Kit Storage:**
   - Save captured palettes and typography under a custom project name (e.g., *"Linear Dark Mode Kit"*) in `chrome.storage.local`.
5. **CSS Variables Exporter:**
   - Generates a ready-to-paste CSS stylesheet:
     ```css
     :root {
       --primary-color: #6366f1;
       --background-dark: #0f172a;
       --text-primary: #f8fafc;
       --font-heading: 'Inter', sans-serif;
       --font-body: 'Lora', serif;
     }
     ```

---

## 3. Security Architecture & Threat Defenses

### 3.1 CSS Injection Sanitization
- Values extracted from untrusted third-party DOMs could theoretically contain CSS injection vectors (`url(javascript:...)`).
- **Defensive Implementation:** Validate extracted hex colors (`^#[0-9a-fA-F]{3,8}$`) and font family names against strict alphanumeric and standard font stack patterns before generating `:root` variables.

### 3.2 Read-Only DOM Ingestion
- Uses `window.getComputedStyle(element)` passively without mutating page DOM or interfering with site scripts.

---

## 4. Verification & "Done When" Checklist
- [ ] **Multi-Site Accuracy:** Verified by manual spot-check across 5 diverse websites.
- [ ] **Restart Persistence:** Saved style kits persist across browser restarts in `chrome.storage.local`.
- [ ] **Drop-in Test:** Pasting the exported CSS variables into a plain HTML document applies the target style scheme seamlessly.

