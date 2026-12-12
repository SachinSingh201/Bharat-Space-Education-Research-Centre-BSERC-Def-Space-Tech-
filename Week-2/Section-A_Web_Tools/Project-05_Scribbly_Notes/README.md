# Project 5: Scribbly Notes (Section A – Web Tools)
**Difficulty:** Medium | **Type:** Offline In-Browser Web Application
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Typed digital notes are efficient to draft but can feel clinical and unengaging to revise from. Many learners retain information significantly better when studying from warm, handwritten notebook layouts.
**Scribbly Notes** converts plain typed notes into organic handwritten notebook pages, introducing subtle human-like variations in line slant, character spacing, and ink pressure.

> **Ethical Usage Rule:** *For personal study and revision notes only. Never submit generated pages as actual handwritten academic submissions.*

---

## 2. Core Functional Requirements
1. **Live Split-Pane Editor:**
   - Left pane: Markdown and plain-text editor with instant auto-save.
   - Right pane: Real-time rendering on simulated notebook paper.
2. **3 Handwriting Styles & Custom Inks:**
   - Styles: Casual Cursive, Clean Architectural Print, Relaxed Student Script.
   - Ink colors: Classic Ballpoint Blue, Archival Gel Black, Fountain Pen Blue-Black, Red Teacher Margin.
   - Paper styles: College Ruled, Engineering Grid, Blank with Left Margin.
3. **Natural Human Variation Algorithm:**
   - Subtle pseudo-random variation in baseline height (`±1.5px`), letter slant angle (`±2°`), and stroke thickness to break robotic uniformity.
4. **Smart Multi-Page Flow & Pagination:**
   - Dynamically calculates line heights and margins.
   - Long documents flow across multi-page notebook sheets without slicing any line of text in half.
5. **High-Resolution Export:**
   - Export single pages or multi-page notebooks as high-resolution PNGs or merged PDFs.

---

## 3. Security & Privacy Defensive Architecture

### 3.1 100% Offline Asset Bundling
- No external font requests to Google Fonts or Typekit at runtime (`Wi-Fi off` compliance).
- Handwriting font files (WOFF2/TTF) are embedded locally or encoded directly in CSS via Data URIs.

### 3.2 Canvas Memory Buffer Quotas
- Prevent canvas memory exhaustion crashes when exporting long multi-page notes:
  - Implement a chunked export pipeline that processes pages sequentially rather than holding 50 high-res canvas buffers simultaneously in memory.

### 3.3 Strict DOM & Markdown Sanitization
- User input is parsed through safe text tokenizers to eliminate any possibility of injected script execution.

---

## 4. Verification & "Done When" Checklist
- [ ] **Clean Page Splitting:** A 3-page study document splits cleanly at notebook rule margins with zero sliced lines.
- [ ] **Offline Execution:** Font rendering and exports work with Wi-Fi completely disabled.
- [ ] **Readability Test:** Printed output is verified by a peer to be natural and pleasant to read.

