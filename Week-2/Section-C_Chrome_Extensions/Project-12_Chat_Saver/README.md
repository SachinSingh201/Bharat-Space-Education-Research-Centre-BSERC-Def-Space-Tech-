# Project 12: Chat Saver (Section C – Chrome Extensions)
**Difficulty:** Medium | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
AI conversations often yield valuable architecture explanations, code snippets, and research tables. Finding them weeks later in native chat sidebars is frustrating, and manual copy-pasting routinely destroys code formatting, table structures, and LaTeX formulas.
**Chat Saver** is a 1-click Chrome extension that exports full or selected conversations from leading AI platforms (ChatGPT, Claude, Gemini) into clean GitHub-Flavored Markdown (`.md`) and styled PDF documents.

---

## 2. Core Functional Requirements
1. **Multi-Platform Scraping Engine:**
   - Supports at least 2 major AI chat platforms (e.g. Claude, ChatGPT, Gemini).
   - Accurately identifies user prompts versus assistant responses across dynamic DOM trees.
2. **Selective Message Archival:**
   - Option to export the entire conversation or cherry-pick specific message subtrees via checkboxes.
3. **High-Fidelity Structure Retention:**
   - Preserves headings, unordered/ordered lists, blockquotes, syntax-highlighted code blocks, tables, and mathematical formulas without formatting degradation.
4. **Dual Export Pipeline:**
   - **Markdown Export:** Clean `.md` file formatted with standard GitHub Flavored Markdown (GFM).
   - **PDF Export:** Cleanly styled, paginated PDF with modern typography and dark code blocks.
5. **Intelligent Naming:**
   - Automatically names the exported file using the chat thread's actual title (e.g. `Explain-RAG-Architecture-2026.md`).

---

## 3. Security Architecture & Threat Defenses

### 3.1 Path Traversal & Filename Sanitization
- Thread titles can contain characters illegal on local filesystems or path traversal sequences (`../`, null bytes, `:`, `*`, `?`, `\`).
- **Defensive Implementation:**
  ```javascript
  function sanitizeFilename(title) {
    return title.replace(/[/\\?%*:|"<>]/g, '-').replace(/\.\.+/g, '').trim().slice(0, 80) || 'chat_export';
  }
  ```

### 3.2 Token & Session Cookie Isolation
- The extension reads only rendered text in the conversation container.
- It never touches `document.cookie`, `localStorage['auth']`, or authorization request headers.

### 3.3 Zero External Server Egress
- 100% client-side export generation; no data sent to any third-party parser.

---

## 4. Verification & "Done When" Checklist
- [ ] **Long Thread Reliability:** Successfully exports a long chat containing 50+ messages without truncation or memory errors.
- [ ] **Code Executability:** Code snippets copied from the exported Markdown run without syntax or indentation errors.
- [ ] **Table Integrity:** Tables retain their column alignments and markdown formatting in the output.
- [ ] **Zero Network Egress:** Chrome DevTools Network tab confirms 0 outbound requests during export.

