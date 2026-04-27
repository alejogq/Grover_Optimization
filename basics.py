### Prelude
import matplotlib.pyplot as plt

import qiskit
import json

print(qiskit.__version__)
# f = open('apikey.json')
# data = json.load(f) # returns JSON object as a dictionary
# token=data["apikey"]

from Q_subGrover import Q_subGrover
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import grover_operator
from qiskit.quantum_info import Statevector
# from typing import List, Optional
# import numpy as np
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# from qiskit_ibm_runtime import QiskitRuntimeService
# service = QiskitRuntimeService()

from qiskit_aer import AerSimulator
import numpy as np

# Import Qiskit
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_state_city
import qiskit.quantum_info as qi

from qiskit.circuit.library import grover_operator
import polars as pl

from qiskit_ibm_runtime import SamplerV2
from qiskit_ibm_runtime.fake_provider import FakeWashingtonV2,  FakeBrisbane,FakeHanoiV2,FakeCambridgeV2

### Fake BackEnds for transpilation
import inspect
from qiskit_ibm_runtime import fake_provider