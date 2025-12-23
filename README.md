# BB84 Quantum Key Distribution (QKD)

A simulation of the **BB84 Protocol**, the first quantum cryptography protocol. This project demonstrates how the fundamental laws of quantum mechanics (specifically the **No-Cloning Theorem** and **Heisenberg's Uncertainty Principle**) guarantee secure communication and intrusion detection.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-6a0dad)
![Security](https://img.shields.io/badge/Security-Quantum--Proof-green)

## Overview

In classical cryptography, security relies on the difficulty of solving mathematical problems (like factoring large numbers). In **Quantum Cryptography**, security relies on the laws of physics.

**The Concept:**
Alice sends qubits to Bob. If an eavesdropper (**Eve**) tries to intercept or measure these qubits, she inevitably disturbs their quantum state. This disturbance introduces a statistical error rate (QBER) that Alice and Bob can detect.

* **Safe Line:** Error Rate $\approx$ 0%
* **Hacked Line:** Error Rate $\approx$ 25%

## Theoretical Background

### 1. The States & Bases
Alice sends bits (0 or 1) encoded in one of two random bases:
* **Rectilinear Basis (+):** $|0\rangle$ and $|1\rangle$
* **Diagonal Basis (X):** $|+\rangle$ and $|-\rangle$

### 2. The Process
1.  **Transmission:** Alice sends a stream of photons (qubits).
2.  **Measurement:** Bob chooses a random basis for each qubit to measure it.
3.  **Sifting (Reconciliation):** Alice and Bob publicly share *which basis* they used (but not the result). They keep only the bits where their bases matched.
4.  **Error Check:** They compare a sample of their keys.

### 3. Why Eve gets caught
If Eve tries to intercept a qubit:
1.  She has to guess a basis (50% chance of being wrong).
2.  If she guesses wrong, she collapses the qubit into the wrong state.
3.  When she re-sends it to Bob, even if Bob guesses the correct basis, there is now a 50% chance he measures the wrong value.
4.  **Total Error Probability introduced by Eve:** $0.5 \text{ (Wrong Basis)} \times 0.5 \text{ (Wrong Result)} = 0.25$ (**25%**).

## Simulation Results

The script simulates two scenarios: a secure channel and a channel with a "Man-in-the-Middle" attack.

### Scenario A: Secure Channel (No Eve)
Alice and Bob communicate directly.
```text
number of generated bits : 500
bits kept in the final key: 254
errors detected: 0
Quantum Bit Error Rate (QBER): 0.00%
No eavesdropping detected. Key is secure.
```
### Scenario B: Compromised Channel (With Eve)
Eve intercepts and measures the qubits.
```text
number of generated bits : 500
bits kept in the final key: 234
errors detected: 66
Quantum Bit Error Rate (QBER): 28.21%
Eavesdropping detected! Key is discarded.
```

### Visual Proof: Error Convergence

To visualize the intrusion detection mechanics, the script plots the **Cumulative Quantum Bit Error Rate (QBER)** over time as Alice and Bob compare more bits.

* **Green Line (Secure):** Stays flat near 0%. Alice and Bob share a perfect key.
* **Red Line (Attacked):** Eve's interference creates noise. The error rate quickly converges to **~25%**, crossing the theoretical detection threshold.

![BB84 Convergence Graph](images/bb84_convergence.png)

## Installation & Usage

### Prerequisites
* Python 3.10+
* Qiskit 1.0+
* NumPy & Matplotlib

### Setup
```bash
# Clone the repository
git clone https://github.com/numaguiot/bb84-quantum-crypto.git
cd bb84-quantum-crypto

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install qiskit qiskit-aer numpy matplotlib
```

### Run the Simulation
```bash
python bb84_simulation.py
```

The script will output the statiscal results in the terminal and generate the convergence graph in the `images/` directory.

## Author
**Numa Guiot**
- LinkedIn: [numaguiot](https://www.linkedin.com/in/numaguiot/)
- Simulated with IBM Qiskit

## License
Academic Project - Open Source (MIT License)
