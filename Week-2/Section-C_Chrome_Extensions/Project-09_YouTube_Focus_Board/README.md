# Project 9: YouTube Focus Board (Section C – Chrome Extensions)
**Difficulty:** Medium | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Opening YouTube to watch a single academic lecture or tutorial frequently results in an hour lost down the algorithmic rabbit hole of recommended clickbait and Shorts.
**YouTube Focus Board** is a Chrome extension that eliminates algorithmic distractions, introduces a dedicated Study List, allows timestamped note-taking, and enforces an intentional "Why are you here?" focus unlock gate.

---

## 2. Core Functional Requirements
1. **Granular Distraction Kill-Switches:**
   - Independent toggles in the extension popup to instantly hide:
     - YouTube Shorts shelf (`#shorts-container`, `ytd-reel-shelf-renderer`)
     - Recommendation sidebar (`#related`)
     - Comments section (`#comments`)
2. **Integrated Study Playlist:**
   - Keep a focused queue of educational videos with checkmark progress tracking.
3. **Timestamped Note Taking:**
   - Take notes directly in the extension drawer while watching.
   - Notes are automatically tagged with the current playback timestamp (e.g. `12:40 · Carnot cycle`).
   - Clicking any note jumps the video directly to that exact moment (`video.currentTime = seconds`).
4. **Daily Watch-Time Monitor:**
   - Displays real-time session watch duration and daily total (e.g. `Today: 38 min`).
5. **Mindful Friction Gate ("Why are you here?"):**
   - When navigating to YouTube, an intentional modal requests your study goal (e.g. *"Revising thermodynamics"*). Unlocks YouTube for 60 minutes before prompting for a check-in.

---

## 3. Chrome Extension Architecture & Security Defenses

### 3.1 SPA Navigation Handling (`yt-navigate-finish`)
- YouTube is a Single Page Application (SPA). Content scripts must not rely on simple page reload events.
- **Implementation:** Listen to custom YouTube window events `yt-navigate-finish` to dynamically re-apply CSS injection and DOM hooks without crashing.

### 3.2 Manifest V3 Scoped Permissions
- Limit host permissions strictly to YouTube domains:
  ```json
  "host_permissions": ["*://*.youtube.com/*"]
  ```
- No `<all_urls>` permission, preserving user browsing privacy.

### 3.3 MutationObserver Throttling
- Throttle DOM mutation checks via `requestIdleCallback` or 200ms debounce to prevent browser thread locking.

---

## 4. Verification & "Done When" Checklist
- [ ] **Seamless SPA Navigation:** Distraction blockers and note hooks continue functioning smoothly as user navigates between videos without page reloads.
- [ ] **Accurate Timestamp Jump:** Clicking a saved timestamp note seeks the video player to that exact second.
- [ ] **Browser Restart Survival:** All study lists, notes, and watch metrics survive a complete Chrome quit and restart.
- [ ] **Effortless Installation:** A peer can load the unpacked extension into `chrome://extensions` using only your installation guide.

