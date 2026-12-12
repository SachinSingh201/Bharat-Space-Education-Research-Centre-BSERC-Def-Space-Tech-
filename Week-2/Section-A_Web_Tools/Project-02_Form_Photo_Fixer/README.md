# Project 2: Form Photo Fixer (Section A – Web Tools)
**Difficulty:** Medium | **Type:** Offline In-Browser Web Application
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Competitive exam and job portals (such as UPSC, SSC, GATE, IBPS, and Passport applications) enforce strict, unforgiving requirements on uploaded candidate photographs and signatures. Users frequently struggle with arbitrary dimensions (e.g. 3.5cm x 4.5cm) and file size constraints (e.g. "between 20 KB and 50 KB").
**Form Photo Fixer** enables one-click cropping, resizing, face-alignment, and precision KB compression running 100% locally on the user's laptop.

---

## 2. Core Functional Requirements
1. **Dual Upload Engine:** Upload candidate photo and signature separately or concurrently.
2. **Preset Catalog:** Pre-configured official templates for major exams:
   - *Preset 1 (e.g., UPSC/Civil Services):* 350x450 px (3.5 x 4.5 cm), 20 KB – 300 KB.
   - *Preset 2 (e.g., SSC CGL/CHSL):* 3.5 x 4.5 cm, 20 KB – 50 KB, clean light background.
   - *Preset 3 (e.g., GATE/NTA):* 3.5 x 4.5 cm, 5 KB – 200 KB, 80% face coverage.
   - *Signature Presets:* 3.5 x 1.5 cm, 10 KB – 20 KB.
3. **Interactive Face & Proportion Guide:** Canvas overlay displaying oval eye-line and chin guides ensuring the applicant's face occupies 70%–80% of the photograph area.
4. **Binary Search JPEG Compressor:** Iterative client-side compression algorithm that adjusts quality parameters step-by-step to land file size just beneath the target ceiling (e.g. 48.5 KB for a 50 KB limit).
5. **Custom Preset Builder:** Ability to specify custom width, height, unit (px, cm, mm), DPI (200/300), and min/max KB limits.
6. **Finished File Export:** Direct download with automated sanitized naming (e.g. `upsc_photo_fixed.jpg`).

---

## 3. Security & Privacy Defensive Architecture

### 3.1 Metadata & EXIF Stripping
- Smartphone cameras embed rich EXIF metadata (GPS latitude/longitude, phone serial numbers, camera model, exact timestamp).
- When a user uploads a photo to an exam site, unstripped EXIF compromises their physical privacy.
- **Defensive Mechanism:** The application passes the image through an HTML5 Canvas `drawImage()` pipeline, automatically discarding all EXIF and geolocation tags. The output is a freshly synthesized JPEG with zero device identifiers.

### 3.2 Image Decompression Bomb Protection
- Adversaries can craft tiny files (e.g., 500 KB) that decompress into gigabytes of raw pixel memory, crashing the browser tab.
- **Defensive Mechanism:** Validate image dimensions before loading into memory. Reject images exceeding 8000x8000 pixels or clamp dimensions prior to canvas allocation.

### 3.3 Zero-Egress Sandbox
- Strict Content Security Policy (`connect-src 'none'`) guarantees no images are dispatched to cloud endpoints.

---

## 4. Verification & "Done When" Checklist
- [ ] **Official Rule Compliance:** Output images meet the official guidelines of at least 3 real public examination notices.
- [ ] **Filesystem Size Verification:** File size reported on disk matches the target KB limit without exceeding it.
- [ ] **Offline Large Photo Processing:** High-resolution phone camera images (10+ MB) process smoothly in airplane mode with Wi-Fi disabled.

