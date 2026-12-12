# Project 8: Auto Rally (Section B – Phone Apps and Games)
**Difficulty:** Tough | **Type:** 2.5D Mobile/Web Game (HTML5 Canvas / Mobile APK)
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Imagine sitting on a train with friends, with zero cellular reception, passing a phone around to see who can clock the fastest lap time on a custom racing game.
**Auto Rally** is a charming, retro-style 2.5D auto-rickshaw arcade racer featuring responsive touch controls, looping curving tracks, road obstacles, collectible rupee coins, and chai nitro boosts.

---

## 2. Core Functional Requirements
1. **Driveable Auto-Rickshaw on Looping Track:**
   - 2.5D pseudo-3D perspective or top-down road physics with smooth acceleration, turning momentum, and drifting feel.
2. **Dual Input Controls (Desktop & Mobile):**
   - Desktop: Keyboard Arrow keys or WASD.
   - Mobile: On-screen touch steering (left/right virtual buttons or touch drag zones) and gas/brake pedals.
3. **Interactive Track Entities:**
   - *Coins:* Collectible gold rupee coins boosting total score.
   - *Obstacles:* Potholes, road barricades, and stray cows that cause spin-outs or speed drops.
   - *Power-Ups:* "Garam Chai" nitro boost providing 5 seconds of invulnerability and high speed.
4. **3-Lap Time Trial:**
   - Real-time lap timer, lap split indicators (`Lap 2/3`), and finish-line crossing triggers.
5. **Persistent Leaderboard / Best Time:**
   - Best lap and best race times saved locally and displayed on start/game-over screens.
6. **Sound Effects & Audio Controls:**
   - Synthesized retro audio via Web Audio API (engine rev, horn honk, coin chime, crash thud) with instant Mute toggle button.

---

## 3. Security & Performance Defensive Architecture

### 3.1 Web Audio Autoplay Policy Compliance
- Modern mobile browsers block audio playback unless initiated by an explicit user gesture (tap/click).
- Audio context is initialized lazily upon first tap ("Start Race" button) to prevent console warnings and silent failures.

### 3.2 High-Score Tamper Protection
- Prevents trivial manipulation of high scores in `localStorage` via simple HMAC/hash verification.

### 3.3 Zero External Assets & 60 FPS Performance
- Rendered using native HTML5 Canvas 2D context with hardware-accelerated `requestAnimationFrame`.
- Zero external image/sound assets required (sprites drawn procedurally or embedded as SVG/Base64).

---

## 4. Verification & "Done When" Checklist
- [ ] **Flight Mode Playability:** Full 3-lap race plays at a stable 60 FPS on a physical phone with airplane mode turned on.
- [ ] **Zero-Instruction Usability:** A friend can pick up the phone and complete a race with no verbal instructions.
- [ ] **Fair Physics & Collision:** Collisions, barrier bounces, and lap crossing triggers feel fair and responsive.
- [ ] **State Persistence:** Best lap time survives a browser reload or device restart.

