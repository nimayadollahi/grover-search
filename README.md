# Grover's Search Algorithm from Scratch

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Qiskit](https://img.shields.io/badge/Qiskit-1.4.1-purple?logo=Qiskit&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)


This project is an educational implementation of Grover's search algorithm using Jupyter Notebook. It walks through the entire process, from problem formulation to quantum circuit execution.

## Key Features: ##

* Clear Explanations: Breaks down the mathematical and quantum mechanical concepts behind the algorithm.

* Visual Circuit Diagrams: Includes images and diagrams (like oracle.png, MCZ.png, Kickback.jpg) to illustrate the quantum gates and circuit structure.

* Hands-on Code: Provides a working implementation that can be run and modified to understand how the algorithm finds a marked item in an unstructured database.

## Getting started

Clone the repository so that the notebook can also access its local images. Use Python 3.10 or newer; the notebook metadata records Python 3.12.9.

```bash
git clone https://github.com/nimayadollahi/grover-search.git
cd grover-search
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook "Grover Search.ipynb"
```

On Windows, activate the environment with `.venv\Scripts\activate` instead.

Open [Grover Search.ipynb](Grover%20Search.ipynb), select the Python environment as the kernel, and run the cells in order.

The dependency file uses Qiskit 1.4.1, the version advertised by this project. The other package versions are not locked; record their versions with `python -m pip freeze` if you need to reproduce an experiment exactly.

## What to explore

1. Construct a phase oracle for one or more marked bitstrings.
2. Build the Grover diffusion operator and complete search circuit.
3. Run the circuit with Qiskit Aer and inspect the measurement histogram.
4. Explore the notebook's quantum-walk visualization.

The simulator examples use 8,000 measurement shots by default. Compare the probability of measuring a marked state with the uniform random baseline, M / 2^n, where M is the number of marked states and n is the number of qubits.

The displayed success-probability ratio is **not** a measured runtime speedup. Grover's theoretical quadratic query advantage and the runtime of a classical circuit simulator are different concepts. These examples do not execute on real quantum hardware.

## 💳 License

This project is open source and available under the [MIT License](LICENSE).

---

## 📟 Author

[![LinkedIn](https://img.shields.io/badge/-Nima%20Yadollahi-0077B5?style=flat-square&logo=LinkedIn&logoColor=white)](https://www.linkedin.com/in/nima-yadollahi-669893279/)
[![GitHub](https://img.shields.io/badge/-@nimayadollahi-181717?style=flat-square&logo=GitHub&logoColor=white)](https://github.com/nimayadollahi)
---

*If you find this repository useful, please consider giving it a ⭐ — it helps others discover it!*

<img src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExaGk1YjAxd3BvcWU5dWwwMHFwNjZ5dWNkbnllOXBwazMzcjB2cnRnMCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l0HlRWOxvtUYYAC7m/giphy.gif" width="600">

