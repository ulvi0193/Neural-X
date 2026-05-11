# Neural-X
Advanced AI-Powered OSINT Framework for Deep Entity Harvesting and Identity Intelligence.
# 🧠 NEURAL-X: AI-Powered OSINT & Identity Intelligence Framework

![Status](https://img.shields.io/badge/Status-Active-brightgreen) ![Version](https://img.shields.io/badge/Version-6.0-blue) ![License](https://img.shields.io/badge/License-MIT-yellow) ![Engine](https://img.shields.io/badge/AI-Llama--3-red)

**Neural-X** is an elite intelligence framework designed for high-speed digital footprinting and identity reconstruction. Using the **Llama-3 Neural Engine**, it performs deep recursive crawling on target domains to identify hidden entities and build comprehensive digital dossiers.

---

## 🔥 Key Features (Lite Edition)
* **🎯 Deep DOM Harvesting:** Extracts hidden emails, handles, and metadata.
* **🌐 Multi-Threaded Recon:** Scans digital nodes in parallel for maximum speed.
* **🧠 Neural Synthesis:** Powered by Llama-3 for basic entity analysis.
* **📄 Ghost Protocol Reporting:** Generates structured intelligence reports in `.txt` format.

---

## 🛠️ How to Run (Quick Start)

Follow these steps to launch the Neural-X engine on your system:

### 1. Clone the Arsenal
```bash
git clone [https://github.com/ulvi0193/Neural-X.git](https://github.com/ulvi0193/Neural-X.git)
cd Neural-X

2. Install Dependencies : pip install requests beautifulsoup4 ollama fpdf cloudscraper
(Note: If you are on Kali Linux and get a 'break-system-packages' error, use: pip install fpdf --break-system-packages)

3. Initialize AI Engine
Neural-X uses Llama-3 as its neural core. Ensure you have Ollama installed: ollama run llama3

4. Execute Neural-X : python3 main.py

## ⚠️ Troubleshooting (Common Issues)
### 1. Fix "externally-managed-environment" Error
If you are using Kali Linux, Ubuntu, or Debian and see an error while installing requirements, use the `--break-system-packages` flag:

pip install requests beautifulsoup4 ollama fpdf cloudscraper --break-system-packages
