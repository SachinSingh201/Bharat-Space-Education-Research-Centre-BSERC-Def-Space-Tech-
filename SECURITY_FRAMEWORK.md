# Security Framework & Protective Engineering Standards
**Bharat Space Education Research Centre (BSERC) – 2-Week Projects**

This document establishes the overarching security, privacy, and integrity standards applicable to all Week 1 and Week 2 projects. Every project must integrate defensive controls as primary architectural components rather than afterthoughts.

---

## 1. Core Threat Model & Defensive Pillars

| Threat Category | Primary Risk in Projects | Mandatory Defense Mechanism |
| :--- | :--- | :--- |
| **Data Exfiltration & Privacy Leakage** | Documents, resumes, bills, notes, and photos sent to external servers without consent. | **Strict Local-First Architecture**: Zero external network egress. All processing (`pdf-lib`, Canvas, LocalStorage) executes entirely client-side on the device. Content Security Policy (`connect-src 'none'`) enforces network blackouts. |
| **Cross-Site Scripting (Stored & DOM-based XSS)** | Malicious payloads in uploaded test questions, resume fields, notes, or scraped job descriptions executing in browser context. | **Context-Aware Encoding & DOM Sanitization**: Use `textContent`, inner-text assignment, and DOMPurify for any HTML interpolation. Disallow dynamic script evaluation (`eval`, `new Function`). |
| **Spreadsheet / CSV Formula Injection** | Malicious formula payloads (`=cmd|' /C ...'!A0`, `+`, `-`, `@`) in scraped job listings or exported test results triggering execution in Excel/Calc. | **CSV Sanitization**: Prefix all string fields starting with `=, +, -, @, \t, \r` with a single apostrophe (`'`) during serialization. |
| **Prototype Pollution & State Tampering** | Corrupted or poisoned JSON backups/question files altering Object prototypes or cheating test scores. | **Defensive JSON Ingestion & Object Freezing**: Use schema validation (Zod/Joi or custom validators), reject `__proto__`, `constructor`, and `prototype` keys, and use HMAC/SHA-256 integrity hashes for sensitive local state (e.g., CBT mock exam timers). |
| **PDF & Image Processing Vulnerabilities** | Malicious PDF JavaScript, decompression bombs, or EXIF metadata containing geolocation/device fingerprints. | **Sanitized Rendering & EXIF Stripping**: Disable PDF script execution streams (`pdf.js` with `disableScripting: true`), re-render images through clean 2D Canvas contexts to flush EXIF metadata, and enforce dimension/buffer thresholds. |
| **Chrome Extension Over-Privilege & Injection** | Manifest V3 permissions abuse, malicious page DOM probing, leakage of session tokens/cookies. | **Minimal Scope & Zero Remote Scripts**: Manifest V3 compliant, explicit `matches` host patterns instead of `<all_urls>`, sanitized `chrome.storage.local` isolation, and automated scrubbing of authorization tokens from captured DOM nodes. |
| **Financial / UPI Link Spoofing** | Forged UPI payment amounts, altered VPA addresses, or malicious parameter injection in bill QR codes. | **Strict UPI URI Parameter Encoding**: Strictly adhere to NPCI UPI specs (`upi://pay?pa=...&pn=...&am=...&cu=INR`). Regex-validate VPAs (`^[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}$`), clamp amounts to 2 decimal places, and prevent URI parameter poisoning. |

---

## 2. Content Security Policy (CSP) Baseline

For all standalone HTML web tools (Week 1 Project 2, Week 2 Section A, Section B game):

```html
<meta http-equiv="Content-Security-Policy" content="
  default-src 'self';
  script-src 'self' 'unsafe-inline';
  style-src 'self' 'unsafe-inline';
  img-src 'self' data: blob:;
  font-src 'self' data:;
  connect-src 'none';
  object-src 'none';
  base-uri 'none';
  form-action 'none';
">
```

> **Rule:** `connect-src 'none'` ensures that even if an unintended script is injected, it is physically impossible for the browser to transmit user files, resumes, or billing details to an external remote endpoint.

---

## 3. Input Sanitization & Serialization Defenses

### 3.1 CSV Injection Mitigation
```javascript
function sanitizeForCSV(value) {
  if (value === null || value === undefined) return '""';
  let str = String(value);
  // Neutralize formula triggers
  if (/^[=\+\-@\t\r]/.test(str)) {
    str = "'" + str;
  }
  return `"${str.replace(/"/g, '""')}"`;
}
```

### 3.2 Prototype Pollution Prevention
```javascript
function safeJSONParse(jsonStr) {
  return JSON.parse(jsonStr, (key, value) => {
    if (key === '__proto__' || key === 'constructor' || key === 'prototype') {
      return undefined; // Drop toxic prototype keys
    }
    return value;
  });
}
```

### 3.3 Safe Redaction Engine (PDF Studio)
A black rectangle drawn over text is **NOT** a redaction:
- Black boxes leave underlying vector glyphs, character coordinates, and selectable text untouched in the PDF stream.
- **Defensive Rule:** The Redaction engine must permanently strip the underlying content stream operators (`TJ`, `Tj`) within the bounding polygon, purge referenced font sub-tables, and flatten the rendered region into a clean bitmap before saving.

---

## 4. Storage Security & Anti-Cheat Mechanisms (CBT Exam Engine)

To prevent cheating or tampering with exam state in `localStorage`:
```javascript
// State tampering detection using Web Crypto API
async function generateStateChecksum(stateObj, salt) {
  const enc = new TextEncoder();
  const data = enc.encode(JSON.stringify(stateObj) + salt);
  const hashBuf = await crypto.subtle.digest('SHA-256', data);
  return Array.from(new Uint8Array(hashBuf)).map(b => b.toString(16).padStart(2, '0')).join('');
}
```

---

## 5. Offline Operation & Dependency Bundling Standards

1. **No External CDNs:** All libraries (`pdf-lib.min.js`, `chart.js`, `canvas-confetti`, fonts) must be bundled locally in the repository or embedded as inline Base64 / data URIs.
2. **Wi-Fi Kill Test:** Every application must be verified by disconnecting all network interfaces (Flight Mode / Wi-Fi off) and verifying full feature availability without console fetch errors.
3. **Graceful Storage Degradation:** In case `localStorage` is full or disabled, applications must fall back to in-memory state with an explicit export download prompt.

