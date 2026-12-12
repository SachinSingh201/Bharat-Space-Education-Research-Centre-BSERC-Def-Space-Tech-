# Chapter 4: Orbital Mechanics and Conic Sections
**Source Identifier:** `SRC-01`
**Author:** Dr. Vikramaditya Sen, Department of Aerospace Engineering
**Reference Text:** Foundations of Astrodynamics and Spaceflight (BSERC Academic Press, 2025)

---

## 4.1 The Two-Body Gravitational Problem

The relative motion of two spherically symmetric point masses $m_1$ and $m_2$ governed solely by Newton's universal law of gravitation is formulated as:

$$\ddot{\mathbf{r}} + \frac{\mu}{r^3}\mathbf{r} = 0$$

where $\mathbf{r}$ is the relative position vector directed from the central body to the orbiting spacecraft, $r = \|\mathbf{r}\|$, and $\mu$ represents the standard gravitational parameter defined as $\mu = G(m_1 + m_2)$. For Earth orbits where the spacecraft mass $m_2 \ll m_1$, we take $\mu_\oplus = 3.986004418 \times 10^{14} \text{ m}^3/\text{s}^2$ (or $398600.44 \text{ km}^3/\text{s}^2$).

### Fundamental Orbital Constants of Motion

In an unperturbed two-body system, two primary vector quantities remain strictly conserved throughout the trajectory:

1. **Specific Angular Momentum Vector ($\mathbf{h}$):**
   $$\mathbf{h} = \mathbf{r} \times \mathbf{v} = \text{constant}$$
   Because $\mathbf{h}$ remains constant in magnitude and spatial orientation, the orbit is strictly planar. The orbital plane passes through the center of mass of the primary body.

2. **Specific Mechanical Energy ($\mathcal{E}$):**
   $$\mathcal{E} = \frac{v^2}{2} - \frac{\mu}{r} = -\frac{\mu}{2a} = \text{constant}$$
   where $v = \|\mathbf{v}\|$ is the instantaneous orbital speed, and $a$ is the semi-major axis of the conic section.

---

## 4.2 The Vis-Viva Equation

The relationship between the instantaneous velocity $v$, current radial distance $r$, and semi-major axis $a$ is given by the Vis-Viva (Latin for "living force") equation:

$$v^2 = \mu \left( \frac{2}{r} - \frac{1}{a} \right)$$

### Orbital Classifications by Energy and Eccentricity ($e$)

- **Circular Orbit ($e = 0, \mathcal{E} < 0$):** Semi-major axis $a = r$. Constant orbital speed $v_c = \sqrt{\frac{\mu}{r}}$.
- **Elliptic Orbit ($0 < e < 1, \mathcal{E} < 0$):** Bounded periodic motion.
  - Periapsis distance: $r_p = a(1 - e)$
  - Apoapsis distance: $r_a = a(1 + e)$
  - Orbital Period ($T$): $T = 2\pi \sqrt{\frac{a^3}{\mu}}$ (Kepler's Third Law)
- **Parabolic Trajectory ($e = 1, \mathcal{E} = 0$):** Escape trajectory where $a \to \infty$. Escape velocity is $v_{esc} = \sqrt{\frac{2\mu}{r}} = \sqrt{2} v_c$.
- **Hyperbolic Trajectory ($e > 1, \mathcal{E} > 0$):** Unbounded flyby trajectory with asymptotic hyperbolic excess velocity $v_\infty = \sqrt{-\frac{\mu}{a}}$.

---

## 4.3 Hohmann Transfer Maneuver

A Hohmann transfer is the two-impulse coplanar orbital maneuver that consumes the theoretical minimum delta-v ($\Delta v$) to transfer a spacecraft between two circular, concentric, coplanar orbits of radii $r_1$ and $r_2$.

### Transfer Ellipse Characteristics
The transfer ellipse has a semi-major axis $a_{tx}$:
$$a_{tx} = \frac{r_1 + r_2}{2}$$

### Velocity Increments
1. **First Impulse ($\Delta v_1$) at Periapsis ($r_1$):**
   $$\Delta v_1 = \sqrt{\frac{\mu}{r_1}} \left( \sqrt{\frac{2r_2}{r_1 + r_2}} - 1 \right)$$

2. **Second Impulse ($\Delta v_2$) at Apoapsis ($r_2$):**
   $$\Delta v_2 = \sqrt{\frac{\mu}{r_2}} \left( 1 - \sqrt{\frac{2r_1}{r_1 + r_2}} \right)$$

3. **Total Velocity Budget ($\Delta v_{total}$):**
   $$\Delta v_{total} = |\Delta v_1| + |\Delta v_2|$$

4. **Time of Flight ($t_{tx}$):**
   The time spent in the transfer ellipse corresponds exactly to half the orbital period of the transfer orbit:
   $$t_{tx} = \frac{T_{tx}}{2} = \pi \sqrt{\frac{a_{tx}^3}{\mu}}$$

---

## 4.4 Classical Keplerian Orbital Elements (COEs)

To uniquely specify the state and trajectory of a satellite in 3D inertial space, six Keplerian elements are required:
1. $a$ — **Semi-major Axis**: Defines the size of the orbit.
2. $e$ — **Eccentricity**: Defines the geometric shape of the conic section ($0 \le e < 1$).
3. $i$ — **Inclination**: The angle between the orbital plane and the reference equatorial plane ($0^\circ \le i \le 180^\circ$).
4. $\Omega$ — **Right Ascension of the Ascending Node (RAAN)**: The celestial longitude where the spacecraft crosses from south to north through the equator.
5. $\omega$ — **Argument of Periapsis**: The angular distance from the ascending node to the periapsis measured in the orbital plane.
6. $\nu$ (or $\theta$) — **True Anomaly**: The instantaneous angular position of the satellite from periapsis along the orbit.

