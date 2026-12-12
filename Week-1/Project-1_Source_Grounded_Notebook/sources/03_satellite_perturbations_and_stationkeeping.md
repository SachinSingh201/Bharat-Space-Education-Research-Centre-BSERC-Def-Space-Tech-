# Satellite Orbit Perturbations and Stationkeeping
**Source Identifier:** `SRC-03`
**Author:** Dr. Nandini Harinath, Senior Mission Planning Scientist
**Publication:** Journal of Spacecraft Guidance, Control, and Dynamics (2024)

---

## 1. Deviations from the Ideal Two-Body Model

Real spacecraft trajectories experience non-Keplerian accelerations due to four major environmental perturbations:
1. Earth's non-spherical gravitational potential (primarily the oblateness harmonic $J_2$).
2. Third-body gravitational attraction from the Moon and the Sun.
3. Atmospheric drag (dominant below 800 km altitude).
4. Solar Radiation Pressure (SRP) (dominant for high area-to-mass ratios).

---

## 2. Earth Oblateness ($J_2$ Perturbation)

Earth is not a perfect sphere but an oblate spheroid, flattened at the poles and bulging at the equator. The second zonal harmonic coefficient is:
$$J_2 = 1.08263 \times 10^{-3}$$

### Secular Effects on Orbital Elements

The $J_2$ potential induces secular (continuous linear) precessions in two classical orbital elements:

1. **Nodal Precession (Regression of Nodes, $\dot{\Omega}$):**
   The orbital plane rotates about Earth's polar axis at a rate:
   $$\dot{\Omega} = -\frac{3}{2} \frac{J_2 R_\oplus^2 \sqrt{\mu}}{a^{7/2} (1 - e^2)^2} \cos(i)$$
   - For prograde orbits ($i < 90^\circ$): $\dot{\Omega} < 0$ (westward regression).
   - For retrograde orbits ($i > 90^\circ$): $\dot{\Omega} > 0$ (eastward progression).
   - For polar orbits ($i = 90^\circ$): $\dot{\Omega} = 0$.

2. **Apsidal Precession (Rotation of Periapsis, $\dot{\omega}$):**
   The major axis of an elliptical orbit rotates within the orbital plane:
   $$\dot{\omega} = \frac{3}{4} \frac{J_2 R_\oplus^2 \sqrt{\mu}}{a^{7/2} (1 - e^2)^2} \left( 5 \cos^2(i) - 1 \right)$$
   - **Critical Inclination:** Notice that $\dot{\omega} = 0$ when $5 \cos^2(i) - 1 = 0 \implies \cos(i) = \frac{1}{\sqrt{5}} \implies i \approx 63.435^\circ$ or $116.565^\circ$.
   - The famous Russian **Molniya orbit** operates at this critical inclination ($63.4^\circ$) so its apogee remains permanently positioned over the Northern Hemisphere without fuel-costly stationkeeping.

---

## 3. Atmospheric Drag & Orbital Decay

In Low Earth Orbit (LEO, $h < 600 \text{ km}$), aerodynamic drag exerts a continuous non-conservative retarding force:

$$\mathbf{a}_{drag} = -\frac{1}{2} \rho v_{rel}^2 \left(\frac{C_D A}{m}\right) \frac{\mathbf{v}_{rel}}{\|\mathbf{v}_{rel}\|}$$

where $\rho$ is atmospheric density, $C_D$ is the aerodynamic drag coefficient ($\approx 2.2$ for bluff bodies), $A$ is the projected cross-sectional area, and $m$ is the satellite mass. Drag strips mechanical energy from the orbit, circularizing an eccentric orbit at perigee before triggering rapid terminal atmospheric re-entry.

