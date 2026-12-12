# BSERC Archive: Past Examination Numerical Problems in Orbital Mechanics
**Source Identifier:** `SRC-06`
**Examination:** AER-602 Spacecraft Dynamics Midterm & Final Examinations (2023-2025)

---

## Question 1: Hohmann Transfer Delta-v Calculation (10 Marks)
A communication satellite is initially deployed in a low-Earth circular parking orbit at an altitude of $h_1 = 300 \text{ km}$. It must be transferred to a geostationary orbit (GEO) at an orbital radius of $r_2 = 42,164 \text{ km}$.
Taking $\mu_\oplus = 398,600 \text{ km}^3/\text{s}^2$ and Earth radius $R_\oplus = 6,378 \text{ km}$:
1. Calculate the initial circular velocity $v_{c1}$ at $r_1 = 6,678 \text{ km}$.
2. Determine the semi-major axis $a_{tx}$ of the transfer ellipse.
3. Calculate the first velocity increment $\Delta v_1$ required at perigee.
4. Calculate the second velocity increment $\Delta v_2$ required at apogee.
5. Compute the total mission velocity increment $\Delta v_{total}$ and the time of flight $t_{tx}$ in hours.

*Model Answer Summary:* $v_{c1} \approx 7.726 \text{ km/s}$, $a_{tx} \approx 24,421 \text{ km}$, $\Delta v_1 \approx 2.425 \text{ km/s}$, $\Delta v_2 \approx 1.465 \text{ km/s}$, $\Delta v_{total} \approx 3.890 \text{ km/s}$, $t_{tx} \approx 5.26 \text{ hours}$.

---

## Question 2: Molniya Orbit Critical Inclination Proof (8 Marks)
Starting from the $J_2$ secular perturbation equation for the rate of change of the argument of periapsis:
$$\dot{\omega} = \frac{3}{4} \frac{J_2 R_\oplus^2 \sqrt{\mu}}{a^{7/2} (1 - e^2)^2} (5 \cos^2(i) - 1)$$
Prove that the apsidal line remains stationary if and only if the orbital inclination $i$ is equal to $63.435^\circ$ or $116.565^\circ$. Explain why this orbit is advantageous for high-latitude satellite communication.

