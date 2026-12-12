# Project 1: PDF Studio (Section A – Web Tools)
**Difficulty:** Tough | **Type:** Offline In-Browser Web Application
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Commercial PDF tools often charge expensive recurring subscriptions or require uploading sensitive personal documents to third-party cloud servers. 
**PDF Studio** is a complete, private, client-side PDF utility running entirely inside the web browser with zero internet required. Files never leave the laptop (`Wi-Fi off · nothing leaves this laptop`).

---

## 2. The 29 Tools Across 5 Functional Groups

```text
PDF STUDIO
├── 1. Organise (8 Tools)
│   ├── Merge (Combine multiple PDFs into one document)
│   ├── Split (Divide by page ranges or extract individual pages)
│   ├── Reorder (Drag-and-drop page thumbnail arrangement)
│   ├── Rotate (Rotate selected pages by 90°, 180°, or 270°)
│   ├── Delete (Remove selected pages)
│   ├── Duplicate (Clone selected pages)
│   ├── Extract Pages (Export selected pages as new PDF)
│   ├── Insert Blank Page (Inject blank canvas for notes/separators)
│   └── Crop (Adjust visible page bounding box margins)
│
├── 2. Edit (9 Tools)
│   ├── Add Text (Custom font size, color, and positioning)
│   ├── Add Image (Overlay PNG/JPEG stamps and seals)
│   ├── Highlight (Semi-transparent vector text highlighter)
│   ├── Draw (Freehand vector pen tool with line-width controls)
│   ├── Shapes (Rectangle, circle, line, arrow vector overlays)
│   ├── Whiteout (Opaque overlay covering unwanted content)
│   ├── Redact (Permanent content stream & text glyph destruction)
│   ├── Sign (Draw or upload digital signature with transparent background)
│   └── Fill Forms (Interactive AcroForm text and checkbox editor)
│
├── 3. Stamp (4 Tools)
│   ├── Watermark (Diagonal translucent text stamp across all pages)
│   ├── Page Numbers (Customizable footer: "Page X of Y", Top/Bottom)
│   ├── Header and Footer (Document title, confidentiality notices)
│   └── Date Stamp (ISO timestamp or formatted date watermark)
│
├── 4. Convert (3 Tools)
│   ├── Images to PDF (Combine JPEG/PNG/WebP photos into clean PDF)
│   ├── PDF to Images (Render pages to high-res PNG/JPEG downloads)
│   └── PDF to Text (Client-side text extraction to TXT/Markdown)
│
└── 5. Finish (5 Tools)
    ├── Compress (Image downsampling and stream compression with delta byte display)
    ├── Edit Details (Update Title, Author, Subject, Keywords metadata)
    ├── Remove Details (Complete sanitization of all document metadata)
    ├── Compare Two PDFs (Visual side-by-side split comparison with diff highlight)
    └── Password Lock (Client-side standard AES encryption & permissions)
```

---

## 3. Security Architecture & Threat Defenses

### 3.1 True Vector Redaction vs. Superficial Overlays
- **Vulnerability:** Standard tools simply draw a black rectangle over text. The underlying text remains in the PDF's content stream and can be selected, copied, or indexed by search engines.
- **Defensive Implementation:** 
  1. Detect all text operators (`Tj`, `TJ`) falling within the redaction bounding box.
  2. Permanently remove character glyphs from the content stream.
  3. Purge corresponding character mapping dictionaries.
  4. Flatten the bounding box into a raw raster image before serialization.
  5. **Verification Test:** Redacted terms must return 0 results when searched via `Ctrl+F` in Adobe Acrobat or Chrome.

### 3.2 Malicious PDF & Script Injection Defense
- Disable internal PDF JavaScript evaluation during preview rendering (`pdfjsLib.GlobalWorkerOptions.workerSrc`, with `disableRange: true` and `disableStream: true`).
- Strip suspicious annotation actions (`/Launch`, `/SubmitForm`, `/URI` to remote scripts).

### 3.3 Zero-Egress Network Isolation
- Enforced Content Security Policy:
  `<meta http-equiv="Content-Security-Policy" content="default-src 'self' 'unsafe-inline' blob: data:; connect-src 'none';">`

---

## 4. Verification & "Done When" Checklist
- [ ] **Offline Resilience:** With laptop Wi-Fi turned off, successfully load and edit a 50-page PDF using tools from all 5 functional groups.
- [ ] **External Compatibility:** The saved output PDF opens without errors or corruption in Adobe Acrobat, Apple Preview, and Chrome.
- [ ] **Searchable Redaction Proof:** Redacted words cannot be selected, copied, or discovered by search in any viewer.
- [ ] **Compress Byte Metric:** The compression tool accurately displays file size before and after optimization in KB/MB.

