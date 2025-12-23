import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import os

if not os.path.exists("images"):
    os.makedirs("images")

def bb84(n_qubits=100, eve=False):
    #step 1 : alice prepares qubits
    #she chooses random bases and bits
    alice_bases = np.random.randint(2, size=n_qubits) 
    alice_bits = np.random.randint(2, size=n_qubits)    

    qubits_sent = []

    for i in range(n_qubits):
        qc = QuantumCircuit(1, 1)

        #if the bit is 1, apply an X gate to have |1>
        if alice_bits[i] == 1:
            qc.x(0)
        
        #if the basis is 1, apply a Hadamard gate to switch to diagonal basis
        if alice_bases[i] == 1:
            qc.h(0)
        qubits_sent.append(qc)
    
    # Step 2: transmission and potential eavesdropping
    # Eve intercepts and measures the qubits if eve=True
    if eve:
        eve_bases = np.random.randint(2, size=n_qubits)

        for i in range(n_qubits):
            #eve chooses a basis to measure
            if eve_bases[i] == 1:
                qubits_sent[i].h(0)
            
            qubits_sent[i].measure(0, 0)

            #eve destroys the qubit state after measurement
            #she must prepare a new qubit to send to bob
            #if she chosed the wrong basis, she corrupted the qubit
            if eve_bases[i] == 1:
                qubits_sent[i].h(0) #hadamard to go back to standard basis
    
    #step 3 : bob receives and measures qubits
    bob_bases = np.random.randint(2, size=n_qubits)
    bob_results = []

    simulator = AerSimulator()

    for i in range(n_qubits):
        qc = qubits_sent[i]

        #bob chooses a basis to measure
        if bob_bases[i] == 1:
            qc.h(0)

        qc.measure(0, 0)

        result = simulator.run(qc, shots=1, memory=True).result().get_memory()[0]
        bob_results.append(int(result))

    #step 4 : shifting 
    #alice and bob share their bases and keep only the matching ones
    errors_sequence = []

    for i in range(n_qubits):
        if alice_bases[i] == bob_bases[i]:
            bit_alice = alice_bits[i]
            bit_bob = bob_results[i]

            is_error = 1 if bit_alice != bit_bob else 0
            errors_sequence.append(is_error)
    return errors_sequence

def analyze_and_plot(scenario, raw_errors):
    n_sifted = len(raw_errors)
    n_errors = sum(raw_errors)  
    qber = n_errors / n_sifted if n_sifted > 0 else 0

    print(f"\n --- {scenario} Scenario --- ")
    print(f"Number of Sifted Bits: {n_sifted}")
    print(f"Number of Errors: {n_errors}")
    print(f"Quantum Bit Error Rate (QBER): {qber:.2%}")

    if qber > 0.11 : 
        print("Warning: High QBER detected! Possible eavesdropping.")
    else:
        print("QBER is within acceptable limits. Communication is secure.")
    return qber

def simulation(n_qubits=1000):
    #scenario without eve
    raw_errors_safe = bb84(n_qubits=n_qubits, eve=False)
    analyze_and_plot("Safe Line", raw_errors_safe)
    #scenario with eve
    raw_errors_hacked = bb84(n_qubits=n_qubits, eve=True)
    analyze_and_plot("Hacked Line", raw_errors_hacked)

    y_safe = np.cumsum(raw_errors_safe) / np.arange(1, len(raw_errors_safe) + 1)
    y_hacked = np.cumsum(raw_errors_hacked) / np.arange(1, len(raw_errors_hacked) + 1)

    plt.figure(figsize=(10, 6))
    plt.plot(y_hacked, label='Hacked Line (with Eve)', color='red', linewidth=2)
    plt.plot(y_safe, label='Safe Line (no Eve)', color='green', linewidth=2)
    plt.axhline(y=0.25, color='gray', linestyle='--', alpha=0.5, label='Theoretical Eve Error Rate (25%)')

    plt.title("Convergence of Error Rate (QBER) in BB84 Protocol", fontsize=16)
    plt.xlabel("Number of Matching Bits", fontsize=14)
    plt.ylabel("Quantum Bit Error Rate (QBER)", fontsize=14)
    plt.ylim(-0.05, 0.5)
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)

    path = "images/bb84_convergence.png"
    plt.savefig(path)
    print(f"Graph saved to {path}")
    plt.show()


if __name__ == "__main__":
    simulation(n_qubits=1000)