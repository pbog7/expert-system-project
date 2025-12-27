# 🔧 BMW F10 Master Technician (Expert System)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![Experta](https://img.shields.io/badge/AI-Experta-green)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen)

An AI-powered diagnostic expert system for the **BMW 5 Series (F10/F11)** chassis.  
This tool simulates the decision-making process of a master technician to diagnose engine, transmission, and drivetrain issues based on user-reported symptoms.

---

## 🏎️ Features

* **Engine Identification:** Automatically detects engine codes (N47, N57, N20, N55, S63) based on model year and name (e.g., "2012 528i").
* **Intelligent Diagnostics:** Uses the Rete algorithm (`experta`) to match symptoms to known failures:
    * *N47/N20 Timing Chains*
    * *N57 Main Bearings*
    * *N55 Oil Leaks & Charge Pipes*
    * *N63 "Hot V" Issues*
* **Data & Specs:** Instant access to torque figures, oil capacities, and performance data.
* **Interactive UI:** Built with **Streamlit** for a chat-like diagnostic experience.

---

## 📂 Project Structure

```text
expert-system-project/
├── facts/                # Knowledge Base (Data Definitions)
│   ├── models.py         # Fact schemas (Engine, Vehicle, Symptom)
│   └── specs.py          # Static data (HP, Torque, Consumption)
├── rules/                # Inference Engine Logic
│   ├── diesel.py         # Rules for N47/N57/B47 engines
│   ├── petrol.py         # Rules for N20/N55/N63 engines
│   └── drivetrain.py     # Rules for ZF8HP, xDrive, and Manuals
├── input_parser.py       # Natural Language Processor (Regex)
├── app.py                # Main Streamlit Application
└── tests/                # Automated Test Suite


🚀 Quick Start

1. Clone the Repository
Open your terminal and run:
git clone [https://github.com/YOUR_USERNAME/expert-system-project.git](https://github.com/YOUR_USERNAME/expert-system-project.git)
cd expert-system-project

2. Install Dependencies
# Create a virtual environment (Recommended)

On Mac/Linux

python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

On Windows

# Option A: Command Prompt (cmd.exe)
python -m venv .venv
.venv\Scripts\activate

# Option B: PowerShell (Default in VS Code)
python -m venv .venv
.venv\Scripts\Activate.ps1


# Install requirements in the virtual environment 
pip install -r requirements.txt

3. Run the Application

streamlit run app.py



🧪 Running Tests
This project includes a comprehensive test suite to ensure diagnostic accuracy.

# Run all diagnostic tests
python run_tests.py