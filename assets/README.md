# 🌹 Crop Simulation Model (Rose) — Model Framework and Equations

## 📋 Table of Contents

- [1. Model Framework](#1-model-framework)
- [2. State Variables](#2-state-variables)
- [3. Equations](#3-equations)
  - [3.1 Leaf Photosynthesis](#31-leaf-photosynthesis)
  - [3.2 Respiration](#32-respiration)
  - [3.3 Carbon Transport](#33-carbon-transport)
  - [3.4 Carbon Balance](#34-carbon-balance)
  - [3.5 Partitioning](#35-partitioning)
  - [3.6 State Update](#36-state-update)
- [4. Partitioning Function](#4-partitioning-function)
- [5. Key Assumptions](#5-key-assumptions)
- [6. Summary](#6-summary)

## 1. Model Framework

```mermaid
graph TD
    A[Environment (PAR, Temperature)] --> B[Leaf-level Photosynthesis (per leaf)]
    B --> C[Shoot Photosynthesis (sum of leaves)]
    C --> D[Carbon Pool (C)]
    D --> E[Import (T_up)]
    D --> F[Respiration (Rm, Rg)]
    D --> G[Export (T_down)]
    E --> H[Available Carbon]
    F --> H
    G --> H
    H --> I[Partitioning (PC_L, PC_S, PC_F)]
    I --> J[Leaf (L)]
    I --> K[Stem (S)]
    I --> L[Flower (F)]
```

---

## 2. State Variables

| Variable | Description |
|----------|-------------|
| \( W_L(t) \) | Leaf dry weight |
| \( W_S(t) \) | Stem dry weight |
| \( W_F(t) \) | Flower dry weight |
| \( C(t) \) | Carbon pool |

---

## 3. Equations

### 3.1 Leaf Photosynthesis

\[ A_i(t) = f(PAR_i, T, age_i) \]

\[ P_{shoot}(t) = \sum A_i(t) \cdot LA_i(t) \]

---

### 3.2 Respiration

**Maintenance respiration:**

\[ R_m(t) = k_m \cdot (W_L + W_S + W_F) \]

**Growth respiration:**

\[ R_g(t) = k_g \cdot P_{shoot}(t) \]

---

### 3.3 Carbon Transport

**Import from base:**

\[ T_{up}(t) = f(stage) \]

**Export to base:**

\[ T_{down}(t) = \begin{cases} 
0 & \text{(early stage)} \\
\text{increasing} & \text{(middle stage)} \\
0.8 \cdot P_{shoot} & \text{(late stage)}
\end{cases} \]

---

### 3.4 Carbon Balance

\[ C_{avail}(t) = P_{shoot} + T_{up} - T_{down} - R_m - R_g \]

---

### 3.5 Partitioning

\[ PC_L + PC_S + PC_F = 1 \]

\[ \Delta W_L = PC_L \cdot C_{avail} \]
\[ \Delta W_S = PC_S \cdot C_{avail} \]
\[ \Delta W_F = PC_F \cdot C_{avail} \]

---

### 3.6 State Update

\[ W_L(t+1) = W_L(t) + \Delta W_L \]
\[ W_S(t+1) = W_S(t) + \Delta W_S \]
\[ W_F(t+1) = W_F(t) + \Delta W_F \]

---

## 4. Partitioning Function

This is a piecewise function based on developmental stages:

- **Stage 1:** Vegetative growth
- **Stage 2:** Bud emergence
- **Stage 3:** Flowering

---

## 5. Key Assumptions

- 🌿 Carbon is conserved
- 🫁 Respiration is proportional to biomass and assimilation
- 🔄 Source–sink relationship depends on development stage
- 📈 Partitioning is stage-dependent
- 🌡️ Leaf temperature equals air temperature

---

## 6. Summary

This model is a **dynamic carbon balance model** that simulates plant growth by linking:

- 🌞 Environment → Photosynthesis
- 🌱 Photosynthesis → Carbon allocation
- 📊 Allocation → Organ growth

---

*Last updated: 2026年4月9日*  

