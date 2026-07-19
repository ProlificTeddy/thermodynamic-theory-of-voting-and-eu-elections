# Thermodynamic Theory of Voting and EU Elections

![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/thermodynamic-voting)
![GitHub issues](https://img.shields.io/github/issues/yourusername/thermodynamic-voting)
![GitHub stars](https://img.shields.io/github/stars/yourusername/thermodynamic-voting?style=social)
![License](https://img.shields.io/github/license/yourusername/thermodynamic-voting)

This repository contains a Python implementation of the research paper **"Thermodynamic theory of voting and EU elections"** by Klaus M. Frahm and Dima L. Shepelyansky ([arXiv:2607.15119v1](https://arxiv.org/pdf/2607.15119v1)). The code models and analyzes voting distributions using principles from thermodynamics and statistical mechanics.

---

## 🌟 Overview

The paper introduces a novel analogy between thermodynamics and voting behavior, where the distribution of party votes in EU elections is modeled using the Rayleigh-Jeans (RJ) law. The theory draws parallels between:

- **Energy levels of coupled nonlinear oscillators** and **vote fractions for political parties**.
- **Thermalization processes in physical systems** and **vote dispersion in elections**.

Key insights include:
- The conservation of total "energy" and "probability norm" leads to a thermalized state.
- The RJ thermalization explains the Lorenz and Pareto curves observed in EU election results.
- The framework also extends to other voting systems, such as French presidential elections, showcasing its generality.

This repository implements the core mathematical models and provides tools to analyze voting data using the proposed thermodynamic framework.

---

## ⚙️ How it Works

The implementation follows the theoretical framework described in the paper:

1. **Thermodynamic Framework**:
   - The voting system is treated as a classical system of coupled nonlinear oscillators.
   - Each party's vote share corresponds to an "energy level" in the system.
   - The conservation of total energy and probability norm leads to a Rayleigh-Jeans distribution.

2. **Vote Distribution Modeling**:
   - The vote fractions are modeled as a function of the system's temperature and energy levels.
   - At low energy states, a condensation phenomenon occurs, leading to a skewed vote distribution.

3. **Lorenz and Pareto Analysis**:
   - The Lorenz curve is used to visualize the inequality in vote distribution.
   - The Pareto principle is applied to quantify the concentration of votes among top parties or candidates.

4. **Validation with Real Data**:
   - The model is tested on EU election results and French presidential election data.
   - Results are compared with empirical distributions to validate the theory.

---

## 📂 Repository Structure

```
thermodynamic-voting/
├── data/
│   ├── eu_elections.csv        # EU election results dataset
│   ├── french_elections.csv    # French presidential election data
├── implementation.py           # Main Python script implementing the model
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
└── LICENSE                     # License file
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have Python installed (>=3.7). Install the required dependencies using:

```bash
pip install -r requirements.txt
```

### Usage

The main script, `implementation.py`, allows you to analyze voting data using the thermodynamic theory. Here's how to use it:

1. **Run the Script**:
   To analyze the EU election data:
   ```bash
   python implementation.py --data data/eu_elections.csv --output results/eu_analysis.png
   ```

   To analyze the French presidential election data:
   ```bash
   python implementation.py --data data/french_elections.csv --output results/french_analysis.png
   ```

2. **Parameters**:
   - `--data`: Path to the CSV file containing voting data. The file should have two columns: `Party/Candidate` and `Votes`.
   - `--output`: Path to save the generated Lorenz and Pareto analysis plots.

3. **Example Output**:
   The script generates visualizations of the Lorenz curve, Pareto curve, and the modeled Rayleigh-Jeans distribution alongside the empirical data.

---

## 📊 Example Results

### EU Election Analysis
![EU Election Results](https://via.placeholder.com/600x300?text=EU+Election+Results)

### French Presidential Election Analysis
![French Election Results](https://via.placeholder.com/600x300?text=French+Election+Results)

---

## 🛠️ Features

- **Thermodynamic Modeling**: Implements the Rayleigh-Jeans distribution for vote fractions.
- **Lorenz and Pareto Curves**: Visualizes vote inequality and concentration.
- **Custom Data Support**: Analyze any election data formatted as a CSV file.
- **Reproducibility**: Reproduce results from the paper using provided datasets.

---

## 📝 Citation

If you use this implementation in your research, please cite the original paper:

```
@article{frahm2023thermodynamic,
  title={Thermodynamic theory of voting and EU elections},
  author={Klaus M. Frahm and Dima L. Shepelyansky},
  journal={arXiv preprint arXiv:2607.15119v1},
  year={2023}
}
```

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the implementation or add new features, please fork the repository and submit a pull request.

1. Fork the repository.
2. Create a new branch:
   ```bash
   git checkout -b feature-name
   ```
3. Commit your changes:
   ```bash
   git commit -m "Add your message here"
   ```
4. Push to the branch:
   ```bash
   git push origin feature-name
   ```
5. Open a pull request.

---

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

For any questions or feedback, feel free to reach out:

- Author: [Your Name](https://github.com/yourusername)
- Email: your.email@example.com

---

Thank you for exploring the **Thermodynamic Theory of Voting and EU Elections**! If you find this project useful, please ⭐ star the repository to show your support.