# Project 6: Reel Monster (Section B – Phone Apps and Games)
**Difficulty:** Level 1: Medium | Level 2: Tough
**Platform:** Android (APK) / Termux / React Native / Native Kotlin
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Opening Instagram Reels or YouTube Shorts for "just two minutes" frequently turns into an hour of mindless doom-scrolling. 
**Reel Monster** introduces a playful, interactive guardian: a cute floating monster bubble overlay that perches on top of Instagram and YouTube, tracks your consumption, grows in size, and delivers humorous, escalating interventions to help you reclaim your time.

---

## 2. Core Functional Requirements
1. **Physical Device Installation:**
   - Real Android application packaged as an installable `.apk`.
2. **Floating Bubble Overlay (`SYSTEM_ALERT_WINDOW`):**
   - Renders a floating, draggable avatar hovering over the screen when Instagram or YouTube is open.
3. **Reel Counter:**
   - Real-time numerical counter visible on the monster bubble.
4. **Operation Levels:**
   - *Level 1 (Manual - Medium):* Single tap on the floating monster bubble increments count whenever a new reel is watched.
   - *Level 2 (Automatic - Tough):* Automated reel transition detection via Android Accessibility Service tracking vertical swipe gestures within target video player views.
5. **Dynamic Monster Evolution & Comedic Lines:**
   - The monster grows visually as reel count climbs and speaks escalating quips:
     - 1–10 reels: *"Just a snack!"*
     - 25+ reels: *"Yum! Your evening tastes great."*
     - 50+ reels: *"Burp. Your homework says hi."*
     - 100+ reels: *"I have consumed your entire future."*
6. **In-App Usage Dashboard:**
   - Main app screen displaying: Today's reel count, estimated minutes lost (e.g. `143 reels · 1h 12m lost`), and a 7-day trend bar graph.

---

## 3. Security, Privacy & Permission Architecture

### 3.1 Principle of Least Privilege: Zero Internet Permission
- The app requires **NO INTERNET ACCESS**.
- `android.permission.INTERNET` is completely omitted from `AndroidManifest.xml`.
- Guarantee: It is impossible for screen-time statistics, watched content, or personal identifiers to leave the physical phone.

### 3.2 Scoped Accessibility Guardrails (Level 2)
- If utilizing `AccessibilityService` for automated reel transition detection:
  - Scope package filtering strictly to `com.instagram.android` and `com.google.android.youtube`.
  - Discard all text inputs, passwords, and user message events.
  - Never capture or log screen text.

### 3.3 Boot Persistence
- Uses `BOOT_COMPLETED` broadcast receiver to restore monster monitoring service after device restarts.
- Local SQLite / Room DB for persistent encrypted daily logs.

---

## 4. Verification & "Done When" Checklist
- [ ] **Physical Device Installation:** The APK compiles and installs cleanly on a physical Android phone without crashing.
- [ ] **Overlay Persistence:** The monster bubble remains floating on top of both Instagram and YouTube Shorts.
- [ ] **Reboot Survival:** Reel count and historical logs survive a complete phone restart.
- [ ] **Level 2 Accuracy:** Over 20 consecutive watched reels, automatic count is accurate to within 2 of manual count.
- [ ] **Zero Internet Guarantee:** Operates 100% offline with no login or account required.

