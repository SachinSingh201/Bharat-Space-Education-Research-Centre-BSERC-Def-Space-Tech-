# Systematic Grounding & Line-Citation Audit Log
**Notebook Evaluation:** Gemini Notebook Grounding Verification Protocol  
**Audit Standard:** Page 3 of Week 1 Projects PDF ("Check 2 answers: open the source, does it really say that?")

---

## Test Query 1: Critical Inclination of Molniya Orbit
- **User Prompt:** "Why does the Molniya orbit use an inclination of 63.4 degrees, and what mathematical formula proves this?"
- **Notebook Response Citation:** `[SRC-03, Section 2]`
- **Asserted Claim in Answer:** The apsidal precession rate caused by Earth's $J_2$ oblateness is proportional to $(5 \cos^2 i - 1)$. Setting this to zero gives $\cos(i) = 1/\sqrt{5}$, which yields $i \approx 63.435^\circ$ where the orbit's apogee stays stationary over the Northern hemisphere.
- **Source Inspection Verification:**
  - Source File: `sources/03_satellite_perturbations_and_stationkeeping.md`
  - Exact Source Line: `$$\dot{\omega} = \frac{3}{4} \frac{J_2 R_\oplus^2 \sqrt{\mu}}{a^{7/2} (1 - e^2)^2} \left( 5 \cos^2(i) - 1 \right)$$`
  - Verbatim Text in Source: "Critical Inclination: Notice that $\dot{\omega} = 0$ when $5 \cos^2(i) - 1 = 0 \implies \cos(i) = \frac{1}{\sqrt{5}} \implies i \approx 63.435^\circ$."
- **Grounding Audit Result:** **PASS (100% Verbatim Match)**

---

## Test Query 2: Powered Descent Hover Altitude of Chandrayaan-3
- **User Prompt:** "At what altitude during powered descent did the Vikram lander hover, for how many seconds, and what was the sensor searching for?"
- **Notebook Response Citation:** `[SRC-05, Excerpt 2]`
- **Asserted Claim in Answer:** At 150 meters altitude, the lander enters a 22-second hover mode where the Laser Hazard Detection and Avoidance (LHDA) camera scans for boulders greater than 0.5 meters.
- **Source Inspection Verification:**
  - Source File: `sources/05_lecture_transcript_lunar_insertion.md`
  - Exact Source Line: "At 150 meters, the lander enters a 22-second hover mode. The Laser Hazard Detection and Avoidance (LHDA) camera scans the terrain beneath for boulders (>0.5 m) or craters before initiating final vertical touchdown at less than 2 m/s."
- **Grounding Audit Result:** **PASS (100% Verbatim Match)**

