# Quadratic Speedup on a Spatial Optimization Algorithm
## Grover Descent Algorithm

**Grover Optimization — Quantum Week 2026**

- Reference: `TP::QAPP::1118`
- Conference: [IEEE Quantum Week 2026](https://qce.quantum.ieee.org/2026/)
- Paper: `QCE26_TP_1118.pdf`

## Overview

This repository supports the paper **"Quadratic Speedup on a Spatial Optimization Algorithm: Grover Descent Algorithm"**.

The project implements and evaluates a Grover-based spatial optimization strategy for locating minimum neighbors in a mesh. It uses a custom quantum subtraction oracle together with amplitude amplification to identify and amplify descending directions in the search space.

## Paper Reference

- Title: **Quadratic Speedup on a Spatial Optimization Algorithm: Grover Descent Algorithm**
- File: `QCE26_TP_1118.pdf`
- Keywords: Grover search, amplitude amplification, quantum optimization, spatial optimization, mesh neighbor minimization

## Authors

- Alejandro Giraldo-Quintero — [Google Scholar](https://scholar.google.com/citations?user=4eRM9ekAAAAJ&hl=en&oi=ao)
- Daniel Sierra-Sosa — [Google Scholar](https://scholar.google.com/citations?user=pM_CCtEAAAAJ&hl=en&oi=ao)
- Adel Elmaghraby — [Google Scholar](https://scholar.google.com/citations?hl=en&user=84U09_IAAAAJ)

## Repository Contents

- `Q_subGrover.py` — custom Grover subtraction oracle and quantum circuit implementation
- `GrovDescent.ipynb` — primary notebook for algorithm development and experiments
- `Neighbors.ipynb`, `Neighbors_FO.ipynb` — additional neighbor search and optimization workflows
- `Experiments/` — real IBM Quantum experiment outputs and exports
- `IdealExperiments/` — ideal simulation experiments and analysis
- `Full_Data.csv`, `Full_Dataibm_fez.csv`, `Full_Dataibm_marrakesh.csv`, `Full_Dataibm_torino.csv` — datasets and collected results
- `requirements.txt` — full dependency list
- `requirementsNoNvidia.txt` — CPU-only dependency list


## Requirements

- Python 3.10
- Qiskit 2.1.1
- Ubuntu 24.04 (recommended)
- Optional GPU support: `qiskit-aer-gpu-cu11`

## Installation

1. Create and activate a Python 3.10 virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
   - or `pip install -r requirementsNoNvidia.txt`
3. Launch Jupyter:
   - `jupyter notebook`
   - or `jupyter lab`

## Usage

Open `GrovDescent.ipynb` for the main algorithm implementation and experimental workflow.

Use `Neighbors.ipynb` and `Neighbors_FO.ipynb` for additional neighbor search and optimization analysis.

## Notes

- This repository is research-focused and targets current NISQ-era quantum hardware.
- GPU acceleration is optional and requires matching CUDA and Qiskit Aer GPU support.
- If using GPU acceleration, verify CUDA compatibility with the installed Qiskit Aer package.

## Original setup for the experiments

The implementation was developed and tested in the following environment:

```text
Python Version: 3.10
Qiskit Version: 2.1.1
Ubuntu 24.04.2 LTS
QISKIT-AER GPU 11: pip install qiskit-aer-gpu-cu11
```

> This package is only available on x86_64 Linux.

```text
# CUDA for other OS different than x86_64 Linux
nvcc: NVIDIA (R) Cuda compiler driver
Copyright (c) 2005-2025 NVIDIA Corporation
Built on Wed_Jul_16_07:30:01_PM_PDT_2025
Cuda compilation tools, release 13.0, V13.0.48
Build cuda_13.0.r13.0/compiler.36260728_0

System: See system.txt

First carefully install CUDA:

For installing CUDA on Ubuntu 24.04:
https://www.digitalocean.com/community/tutorials/install-cuda-cudnn-for-gpu#installing-cuda-on-ubuntu

Then carefully build Qiskit Aer from source:
https://github.com/Qiskit/qiskit-aer/blob/main/CONTRIBUTING.md

python ./setup.py bdist_wheel -- -DAER_THRUST_BACKEND=CUDA -DAER_CUDA_ARCH="7.0" --
```

