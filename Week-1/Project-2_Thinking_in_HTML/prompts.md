# Prompt Iteration & Engineering Log
**BSERC GenAI Internship – Week 1 Project 2: Thinking in HTML**
**Student:** [Your Name] | **Track:** Interactive Web Tools

This document logs every prompt sent to the AI agent across development rounds, tracking iterative refinements and multi-effort benchmarking (Low, Medium, High).

---

## Tool 1: Revision or Teaching Dashboard (`01_revision_dashboard.html`)

### Iteration 1 (Version 1 Base Prompt - High Effort)
> **Who:** A student revising for competitive examinations under tight deadlines.  
> **What:** An all-in-one revision dashboard showing topic completion, upcoming exam countdown, flashcard review, and a mini scored quiz.  
> **Do (5+ Controls):**  
> 1. Topic checkboxes that dynamically update a percentage progress ring.  
> 2. An exam target date picker that calculates days, hours, and minutes left.  
> 3. An interactive flashcard widget with a "Flip Card" button and Next/Previous navigation.  
> 4. A 5-question multiple-choice quiz with immediate correct/incorrect coloring and score tally.  
> 5. A "Reset Session" button with confirmation modal.  
> **Rules:** Return ONE single complete self-contained HTML file in a single code block with embedded CSS and JS. No external CDN scripts or fonts. Must work offline with Wi-Fi off and scale cleanly to mobile. Include a strict Content Security Policy meta tag (`connect-src 'none'`).

### Iteration 2 (Refinement Prompt - Medium Effort)
> "In the quiz section, selecting an answer currently clears the other questions' states, and on mobile screens under 400px width, the flashcard text overflows the card boundary. Fix these two issues: isolate question state per radio group and add flexible viewport wrapping with CSS flexbox. Ensure zero layout shift."

### Iteration 3 (Polish & Security Check - Low Effort)
> "Add a subtle sound synthesis using Web Audio API on quiz completion, add a dark mode toggle button (control #6), and ensure all user inputs are strictly escaped against XSS."

---

## Tool 2: Money Explorer (`02_money_explorer.html`)

### Iteration 1 (Base Prompt - High Effort)
> **Who:** A working professional reviewing monthly credit card and UPI expenditures.  
> **What:** An expense analytics explorer with visual category distribution, duplicate transaction alerts, and an interactive savings target calculator.  
> **Do (5+ Controls):**  
> 1. Filter transactions by category pills (Food, Rent, Utilities, Entertainment, Transit).  
> 2. Date range filter dropdown (All, Last 7 Days, Last 30 Days).  
> 3. Duplicate payment detection card highlighting transactions of identical amounts within 24 hours, with a "Confirm Duplicate" / "Dismiss" toggle.  
> 4. Interactive monthly savings slider ($0 to $2,000 / ₹0 to ₹1,50,000) projecting 12-month compound interest in real time.  
> 5. "Add Transaction" inline form that re-computes category totals immediately.  
> **Rules:** Single self-contained HTML file. Render the expense breakdown using pure inline reactive SVG paths (no Chart.js CDN). Responsive layout for mobile and laptop. `connect-src 'none'` CSP included.

### Iteration 2 (Refinement Prompt - Medium Effort)
> "The duplicate detection algorithm should ignore transactions that occurred more than 48 hours apart, and the savings projection slider currently does not update the compound interest line graph smoothly. Make the slider trigger a requestAnimationFrame redraw of the SVG projection curve."

---

## Tool 3: Interactive 2D/3D Model (`03_solar_orbit_model.html`)

### Iteration 1 (Base Prompt - High Effort)
> **Who:** A science student visualizing gravitational orbital dynamics and Kepler's laws.  
> **What:** An interactive canvas simulation of a central star and 4 orbiting planets with dynamic velocity vectors and orbital eccentricity.  
> **Do (5+ Controls):**  
> 1. Simulation speed slider (0.1x to 10.0x).  
> 2. Planet focus selector (Sun, Terrestrial Planet, Gas Giant) that centers the camera.  
> 3. Toggle for orbital trails / trajectory fading.  
> 4. Gravitational mass slider modifying the central star's pull.  
> 5. Play / Pause / Step-forward animation buttons.  
> 6. Touch-and-drag pan and pinch/scroll zoom.  
> **Rules:** Single self-contained HTML file using HTML5 2D Canvas context. Zero external libraries. 60 FPS performance. Safe offline execution.

---

## Tool 4: Decision Helper (`04_decision_helper.html`)

### Iteration 1 (Base Prompt - High Effort)
> **Who:** An engineer deciding between 4 job offers with differing compensation, culture, commute, and growth potential.  
> **What:** A Weighted Multi-Criteria Decision Analysis (MCDA) matrix with live recalculating rank cards and sensitivity charts.  
> **Do (5+ Controls):**  
> 1. Weight sliders for 4 criteria (Compensation, Growth, Culture, WFH/Commute) normalizing to 100%.  
> 2. Rating step-inputs (1-10) for each of the 4 candidates.  
> 3. Live re-ordering rank cards with animated CSS position transitions.  
> 4. "Sensitivity Analysis" toggle showing what score change would flip #1 and #2.  
> 5. "Export Matrix" button downloading a clean JSON configuration.  
> **Rules:** Single HTML file. Pure client-side calculations. Prototype-safe JSON parsing.

---

## Tool 5: Interactive Presentation (`05_interactive_deck.html`)

### Iteration 1 (Base Prompt - High Effort)
> **Who:** A speaker giving a 10-slide keynote on Generative AI and Autonomous Agents.  
> **What:** A slide deck presentation tool with slide indicators, keyboard navigation, embedded dynamic charts, and an audience check-in quiz.  
> **Do (5+ Controls):**  
> 1. Left/Right keyboard arrows and on-screen Next/Previous buttons.  
> 2. Slide drawer index modal jumping directly to any slide.  
> 3. Fullscreen toggle button (`requestFullscreen`).  
> 4. Interactive bar chart on Slide 6 with selectable metric tabs (Parameters, Latency, Cost).  
> 5. Multi-choice knowledge check on Slide 9 with instant score tally.  
> **Rules:** Single HTML file. Mobile touch swipe gestures (`touchstart`, `touchend`). Clean typography. Offline functional.

---

## Multi-Effort Benchmarking Summary

| Effort Level | Output Characteristics & Observations | Recommendation |
| :--- | :--- | :--- |
| **Low Effort** | Code generates rapidly, but complex math/SVG animations frequently produce clipping bugs or simplified mockups with placeholder functions. | Suitable for rapid prototyping of simple forms and static cards. |
| **Medium Effort** | Generates solid functional logic and clean layouts. Occasional edge-case layout glitches on very narrow mobile viewports (<360px). | Good balance for standard dashboards and utilities. |
| **High Effort** | Flawless single-file architecture, comprehensive error handling, inline SVG rendering, zero external dependencies, robust CSP headers, and edge-case mobile responsiveness. | **Mandatory** for complex physics canvas simulations and multi-state test engines. |

