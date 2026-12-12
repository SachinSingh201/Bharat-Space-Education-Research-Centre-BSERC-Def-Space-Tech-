# Technical Report: Chandrayaan Trajectory & Earth-Bound Phase Design
**Source Identifier:** `SRC-02`
**Organization:** Flight Dynamics & Space Operations Division, ISRO Technical Documentation
**Document Code:** ISRO-STR-FD-2023-088

---

## 1. Launch Injection and Parking Orbit

The Chandrayaan-3 composite module was injected into an elliptical Geosynchronous Transfer Orbit (GTO)-like parking orbit by the LVM3-M4 launch vehicle from SDSC SHAR, Sriharikota:
- Perigee altitude ($h_p$): $170 \text{ km}$
- Apogee altitude ($h_a$): $36,500 \text{ km}$
- Orbital Inclination ($i$): $21.3^\circ$
- Injection argument of perigee: $178.2^\circ$

---

## 2. Earth-Bound Manoeuvres (EBMs) Strategy

Due to payload mass constraints and launcher capability, direct high-thrust lunar injection was replaced by a step-wise apogee raising strategy utilizing the spacecraft's 440 N Liquid Apogee Motor (LAM) firing strictly at perigee.

### Summary of Earth-Bound Firing Sequence

| Manoeuvre | Execution Date | Targeted Apogee Altitude | Burn Duration | Achieved Velocity Increment ($\Delta v$) |
| :--- | :--- | :--- | :--- | :--- |
| **EBM-1** | 15 July 2023 | $\approx 41,762 \text{ km}$ | $240 \text{ s}$ | $98.5 \text{ m/s}$ |
| **EBM-2** | 17 July 2023 | $\approx 41,603 \text{ km}$ (Orbit fine-tune) | $120 \text{ s}$ | $49.2 \text{ m/s}$ |
| **EBM-3** | 18 July 2023 | $\approx 51,400 \text{ km}$ | $310 \text{ s}$ | $128.4 \text{ m/s}$ |
| **EBM-4** | 20 July 2023 | $\approx 71,600 \text{ km}$ | $390 \text{ s}$ | $162.1 \text{ m/s}$ |
| **EBM-5** | 25 July 2023 | $\approx 127,603 \text{ km}$ | $450 \text{ s}$ | $186.7 \text{ m/s}$ |

### Trans-Lunar Insertion (TLI)
On August 1, 2023, the critical Trans-Lunar Injection (TLI) burn was performed near perigee:
- Resulting Apogee: $\approx 369,328 \text{ km}$ (reaching the Moon's orbital plane)
- TLI $\Delta v$: $\approx 276.4 \text{ m/s}$
- Trajectory: Lunar Transfer Trajectory (LTT) with a 5-day ballistic cruise time.

---

## 3. Lunar Orbit Insertion (LOI) & Orbit Reduction

On August 5, 2023, as the spacecraft entered the Moon's gravitational sphere of influence ($R_{SOI,Moon} \approx 66,000 \text{ km}$), a retrograde burn was executed to insert Chandrayaan into a capture orbit:
- Initial Lunar Capture Orbit: $164 \text{ km} \times 18,074 \text{ km}$
- Retrograde LOI $\Delta v$: $\approx 360.2 \text{ m/s}$
- Stepwise de-orbiting burns on August 6, 9, 14, and 16 successively reduced the lunar orbit from $174 \text{ km} \times 1,437 \text{ km}$ down to a stable circular $100 \text{ km} \times 100 \text{ km}$ polar orbit ($i = 90^\circ$).

