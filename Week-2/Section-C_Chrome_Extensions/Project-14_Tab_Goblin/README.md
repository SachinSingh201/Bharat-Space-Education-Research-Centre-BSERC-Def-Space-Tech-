# Project 14: Tab Goblin (Section C – Chrome Extensions)
**Difficulty:** Medium | **Manifest:** Manifest V3
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Having 40+ browser tabs open overwhelms laptop RAM, spins cooling fans, and causes visual chaos, but users hesitate to close tabs for fear of losing research context or half-filled forms.
**Tab Goblin** is an interactive memory-saving extension featuring an animated goblin mascot whose mood changes as tab count rises. It frees gigabytes of memory by putting idle tabs to sleep using Chrome's native `chrome.tabs.discard()` API without losing tab URLs, titles, or navigation history.

---

## 2. Core Functional Requirements
1. **Dynamic Goblin Avatar & Mood States:**
   - Displays real-time tab tally (e.g. `47 tabs open · 31 asleep · goblin is full`).
   - Goblin mood shifts dynamically:
     - 1–10 tabs: Happy / Sleeping.
     - 11–25 tabs: Alert / Munching.
     - 26+ tabs: Stuffed / Panting.
2. **Idle-Time Tab Sorter:**
   - Lists all open tabs sorted chronologically by last accessed timestamp (e.g. `Physics lecture · 3 days old`).
3. **Lossless Memory Hibernation ("Feed the Goblin"):**
   - Puts inactive tabs to sleep via `chrome.tabs.discard(tabId)`.
   - Frees tab RAM immediately while leaving the tab visible in the Chrome tab strip. Clicking the tab wakes it instantly.
4. **Whitelisted "Keep List":**
   - Allows users to tag critical tabs with a "Keep" badge that the goblin will never touch.
5. **Session Snapshot & Full Restore:**
   - One-click "Save Session" button backing up all open URLs into a named session snapshot, with complete restoration even after a browser restart.

---

## 3. Security Architecture & Threat Defenses

### 3.1 Smart Discard Safeguards
- **Form Data Protection:** The extension checks if a tab contains an active, dirty web form (`document.querySelector('form')` with modified inputs) and flags it as protected so half-filled forms are never discarded.
- **Audio/Media Protection:** Never discards tabs with active media playback (`tab.audible === true`).
- **Pinned Tab Safety:** Automatically preserves pinned tabs.

### 3.2 Scoped Manifest V3 Permissions
- Requires only `tabs` and `storage` permissions.
- Zero host permissions needed for remote URLs.

---

## 4. Verification & "Done When" Checklist
- [ ] **Tab Scalability:** Smoothly manages and lists 30+ open tabs without UI lag or memory spikes.
- [ ] **Form Safety:** A tab with a partially filled form is never accidentally discarded or cleared.
- [ ] **Session Restoration:** Saved sessions restore correctly after a complete Chrome quit and restart.
- [ ] **Clean Wakeup:** Clicking a sleeping/discarded tab reloads its contents cleanly without losing the URL.

