# Playwright Python BDD Automation Framework (Behave / Gherkin) 🥒🎭🐍

[![Playwright Python BDD Test Suite](https://github.com/ihemadrireddy/playwright-python-bdd-behave-framework/actions/workflows/bdd_playwright.yml/badge.svg)](https://github.com/ihemadrireddy/playwright-python-bdd-behave-framework/actions)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Playwright](https://img.shields.io/badge/playwright-v1.49%2B-2EAD33.svg)
![Behave](https://img.shields.io/badge/behave-cucumber--bdd-green.svg)
![License](https://img.shields.io/badge/license-MIT-green)

A production-grade **Behavior-Driven Development (BDD)** test automation framework implemented with **Python**, **Playwright**, and **Behave** (Gherkin syntax - Cucumber for Python). Built with the **Page Object Model (POM)** design pattern, hooks lifecycle management, failure tracing, and CI/CD via **GitHub Actions**.

---

## 🌟 Key Features

- **Behavior-Driven Development (BDD)**: Human-readable Gherkin feature files (`Given / When / Then / And`) bridging QA, product, and engineering.
- **Page Object Model (POM)**: Decoupled UI page models (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`) for maximum reusability and maintainability.
- **Context Lifecycle & Hooks (`environment.py`)**: Automatic browser launching, isolated browser contexts, Playwright failure trace recordings (`.zip`), and automated screenshot captures.
- **Scenario Outlines & Parameterization**: Data-driven testing right within `.feature` files via Gherkin `Examples` tables.
- **Tag-based Test Execution**: Target specific features and scenarios with tags (`@smoke`, `@regression`, `@auth`, `@inventory`, `@checkout`).
- **CI/CD Integration**: Fully automated GitHub Actions workflow (`.github/workflows/bdd_playwright.yml`).

---

## 📁 Architecture Overview

```text
playwright-python-bdd-behave-framework/
│
├── .github/
│   └── workflows/
│       └── bdd_playwright.yml        # GitHub Actions CI workflow
│
├── features/
│   ├── login.feature                # Authentication Gherkin scenarios
│   ├── inventory.feature            # Product catalog & sort scenarios
│   ├── checkout.feature             # End-to-end checkout scenarios
│   │
│   ├── steps/                       # Step definitions
│   │   ├── auth_steps.py
│   │   ├── inventory_steps.py
│   │   └── checkout_steps.py
│   │
│   ├── pages/                       # Page Object Model layer
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   ├── cart_page.py
│   │   └── checkout_page.py
│   │
│   ├── utils/
│   │   └── config.py                # Environment configurations
│   │
│   └── environment.py               # Behave hooks (before/after all/scenario)
│
├── behave.ini                       # Behave runtime configuration
├── requirements.txt                 # Dependencies
├── .env.example                     # Environment template
└── README.md                        # Framework documentation
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- Git installed and configured

### 1. Clone the Repository

```bash
git clone https://github.com/ihemadrireddy/playwright-python-bdd-behave-framework.git
cd playwright-python-bdd-behave-framework
```

### 2. Setup Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies & Playwright Browsers

```bash
pip install --upgrade pip
pip install -r requirements.txt
playwright install --with-deps chromium
```

---

## 🧪 Running BDD Tests

### Run all feature files:
```bash
behave
```

### Run tests with specific tags:
```bash
# Run only smoke scenarios
behave --tags=@smoke

# Run full regression suite
behave --tags=@regression

# Run authentication feature
behave --tags=@auth
```

### Run a specific feature file:
```bash
behave features/login.feature
```

---

## 📊 Reports & Debugging Artifacts

- On failure, Playwright automatically saves full-page screenshots to `reports/screenshots/` and tracing archives to `reports/traces/`.
- Inspect recorded traces interactively:
  ```bash
  playwright show-trace reports/traces/<scenario_name>.zip
  ```

---

## 👤 Author

**Hemadri Reddy**
- GitHub: [@ihemadrireddy](https://github.com/ihemadrireddy)
- Role: SDET / QA Automation Engineer

---

## 📄 License
MIT License
