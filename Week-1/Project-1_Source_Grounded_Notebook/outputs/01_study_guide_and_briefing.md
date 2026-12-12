# Comprehensive Study Guide & Executive Briefing
**Topic:** Orbital Mechanics, Earth-Bound Manoeuvres, and Spacecraft Perturbations  
**Notebook Model:** Gemini Notebook (NotebookLM Grounded Architecture)  
**Curriculum Track:** Space Science & Aerospace Engineering (BSERC)

---

## 1. Executive Summary & Core Principles

Spacecraft orbital trajectories are founded on the classical two-body gravitational problem. For Earth-centric systems, the relative motion vector satisfies $\ddot{\mathbf{r}} + \frac{\mu}{r^3}\mathbf{r} = 0$, where the Earth's standard gravitational parameter is $\mu_\oplus = 3.9860044 \times 10^{14} \text{ m}^3/\text{s}^2$ [[1] SRC-01, Sec 4.1]. Unperturbed two-body dynamics dictate that two key physical quantities remain strictly conserved across all orbital phases:
- **Specific Angular Momentum ($\mathbf{h} = \mathbf{r} \times \mathbf{v}$)**, which confines the satellite's motion to an unvarying 2D plane passing through the central body's center of mass [[2] SRC-01, Sec 4.1].
- **Specific Mechanical Energy ($\mathcal{E} = \frac{v^2}{2} - \frac{\mu}{r} = -\frac{\mu}{2a}$)**, dictating that instantaneous speed is governed by the Vis-Viva relation $v^2 = \mu(\frac{2}{r} - \frac{1}{a})$ [[3] SRC-01, Sec 4.2].

---

## 2. Orbital Transfer Strategies: Impulsive vs. Phased Maneuvers

### 2.1 The Minimum-Energy Hohmann Transfer
Transferring between two coplanar circular orbits of radius $r_1$ and $r_2$ with minimal propellant consumption requires a two-impulse semi-elliptical transfer trajectory with semi-major axis $a_{tx} = \frac{r_1 + r_2}{2}$ [[4] SRC-01, Sec 4.3].
- First burn at periapsis: $\Delta v_1 = \sqrt{\frac{\mu}{r_1}}(\sqrt{\frac{2r_2}{r_1 + r_2}} - 1)$
- Second burn at apoapsis: $\Delta v_2 = \sqrt{\frac{\mu}{r_2}}(1 - \sqrt{\frac{2r_1}{r_1 + r_2}})$
- Total velocity increment for a LEO (300 km) to GEO (42,164 km) transfer is $\Delta v_{total} \approx 3.89 \text{ km/s}$ with a transfer duration of $5.26 \text{ hours}$ [[5] SRC-06, Question 1].

### 2.2 ISRO's Multi-Step Earth-Bound Apogee Raising Strategy
Unlike high-thrust launchers that execute direct Trans-Lunar Injection (TLI), Chandrayaan-3 utilized a mass-optimized sequence of 5 Earth-Bound Manoeuvres (EBMs) via its 440 N Liquid Apogee Motor (LAM) firing strictly at perigee to raise apogee from 36,500 km to over 127,600 km prior to the 276.4 m/s TLI burn on August 1, 2023 [[6] SRC-02, Sec 2].

---

## 3. Real-World Perturbations & Critical Orbits

### 3.1 Earth Oblateness ($J_2$)
Because the Earth is an oblate spheroid ($J_2 = 1.08263 \times 10^{-3}$), the equatorial mass bulge exerts a torque causing two secular drifts [[7] SRC-03, Sec 2]:
1. **Nodal Regression ($\dot{\Omega}$):** Precession of the line of nodes about the polar axis.
2. **Apsidal Precession ($\dot{\omega}$):** Rotation of the major axis within the orbital plane governed by $\dot{\omega} \propto (5 \cos^2 i - 1)$.
- When $5 \cos^2 i - 1 = 0 \implies i = 63.435^\circ$ (Critical Inclination), apsidal rotation ceases completely. This enables the **Molniya Orbit**, which permanently anchors its apogee over high-latitude territories [[8] SRC-03, Sec 2; SRC-06, Question 2].

---

## 4. Lunar Capture & Descent Execution

As a spacecraft approaches the Moon on a hyperbolic trajectory, it must fire retrograde with approximately $360 \text{ m/s}$ of negative $\Delta v$ to enter an initial $164 \times 18,074 \text{ km}$ lunar capture orbit [[9] SRC-02, Sec 3; SRC-05, Excerpt 1]. The powered lunar descent follows 4 distinct closed-loop phases:
1. **Rough Braking (30 km to 7.4 km)**: Horizontal speed reduced from $1,680 \text{ m/s}$ to $358 \text{ m/s}$.
2. **Attitude Hold (7.4 km to 6.8 km)**: Pitching to 50 degrees for optical sensor terrain lock.
3. **Fine Braking (6.8 km to 800 m)**: Near-vertical alignment, velocity reduced to $60 \text{ m/s}$.
4. **Terminal Descent & Hazard Avoidance (150 m to touchdown)**: 22-second hover with Laser Hazard Detection and Avoidance (LHDA) scanning for rocks $>0.5\text{m}$, concluding with vertical touchdown at $<2 \text{ m/s}$ [[10] SRC-05, Excerpt 2].

