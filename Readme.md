# Configuration

## Python Version: 3.10
## Qiskit Version: 2.1.1
## Ubuntu 24.04.2 LTS
## QISKIT-AER GPU 11: pip install qiskit-aer-gpu-cu11
### This package is only available on x86_64 Linux
# CUDA  for other OS different than x86_64 Linux)
nvcc: NVIDIA (R) Cuda compiler driver
Copyright (c) 2005-2025 NVIDIA Corporation
Built on Wed_Jul_16_07:30:01_PM_PDT_2025
Cuda compilation tools, release 13.0, V13.0.48
Build cuda_13.0.r13.0/compiler.36260728_0

## System: See system.txt

First Carefully install CUDA:

For installing CUDA on Ubuntu 24.04

https://www.digitalocean.com/community/tutorials/install-cuda-cudnn-for-gpu#installing-cuda-on-ubuntu

Then carefully build Qiskit-aer from the source:

Installing CUDA support on Qiskit-AER

https://github.com/Qiskit/qiskit-aer/blob/main/CONTRIBUTING.md

python ./setup.py bdist_wheel -- -DAER_THRUST_BACKEND=CUDA -DAER_CUDA_ARCH="7.0" --