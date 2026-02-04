# 📘 OrangeHRM Automation Framework (Python + Selenium + PyTest)

## 📌 Overview
This project is a **real-time Hybrid Automation Testing Framework** developed using **Python, Selenium WebDriver, and PyTest** to automate the **OrangeHRM web application**.

The framework is designed following **industry best practices** with a strong focus on:
- Maintainability
- Reusability
- Scalability
- CI/CD readiness

It is not just a collection of Selenium scripts, but a **structured automation solution** suitable for real-world QA projects.

---

## 🚀 Key Highlights
- Hybrid Framework (Configuration + Data Driven)
- Page Object Model (POM) design
- Externalized configuration management
- Reusable UI interaction layers
- Centralized logging mechanism
- Automatic screenshot capture on failure
- HTML test execution reports
- CI/CD friendly execution

---

## 🛠 Technology Stack
- **Language:** Python  
- **Automation Tool:** Selenium WebDriver  
- **Test Framework:** PyTest  
- **Reporting:** PyTest HTML Reports  
- **Data Handling:** OpenPyXL  
- **Driver Management:** WebDriver Manager  

---

## 🧠 Framework Design Approach

### 🔹 Hybrid Automation Framework
This framework combines multiple automation approaches:
- **Configuration-Driven:** Execution settings are controlled via external `.ini` files.
- **Data-Driven:** Test data can be read from Excel files.
- **Modular Design:** Reusable page actions and utilities.

This approach makes the framework flexible and easy to scale.

---

## 🧱 Framework Architecture (Conceptual)

**Test Case → Page Layer → Selenium WebDriver → Browser**

- Test cases define *what* to test.
- Page classes define *how* to interact with the UI.
- Selenium handles browser-level interactions internally.

This ensures clean separation of responsibilities.

---

## 📁 Project Structure

oranagehrm_python_qa
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── run.bat
│
├── Configurations/
│ ├── config.ini
│ ├── environments.ini
│ └── execution.ini
│
├── Pages/
│ ├── Login.py
│ └── CustomerManagement.py
│
├── TestCases/
│ └── test_login.py
│
├── Utilities/
│ ├── readProperties.py
│ ├── customLogger.py
│ └── XLUtils.py
│
├── Logs/
├── Reports/
└── Screenshots/


---

## ⚙️ Configuration Management

All execution-related values are externalized:
- Application URL
- Browser type
- Environment selection
- Execution mode (headless / normal)
- Timeouts

This allows tests to run in different environments **without changing code**.

---

## 🧩 Page Object Model (POM)

The **Pages layer** encapsulates:
- Web element locators
- UI interaction methods

Benefits:
- Improves readability
- Reduces code duplication
- Simplifies maintenance when UI changes

Assertions are intentionally avoided in page classes.

---

## 🧪 Test Layer

Test cases:
- Contain only test logic and assertions
- Call reusable methods from page classes
- Remain clean and readable

This separation makes tests easy to understand and maintain.

---

## 🧰 Utilities Layer

The Utilities layer provides reusable services:
- **Configuration Reader:** Reads `.ini` files
- **Custom Logger:** Centralized logging for debugging
- **Excel Utility:** Supports data-driven testing

---

## 📊 Logging, Reporting & Screenshots

- **Logs:** Capture step-by-step execution details
- **Screenshots:** Automatically taken on test failure
- **Reports:** HTML reports generated after execution

These features make debugging and result analysis efficient.

---

## ▶️ How to Run the Project

### 🔹 Install Dependencies
```bash
pip install -r requirements.txt

## ▶️ Execute all tests

pytest -s -v -m "sanity" --html=./Reports/report.html tests/ --browser chrome

## Execute the batch file
Method 1: Double-Click (Easiest)
Go to your project folder
Find run.bat
Double-click it -run.bat

Method 2: Run from Command Prompt (Recommended)
Open Command Prompt
Navigate to your project directory:
Execute the batch file:
D:\Practice_5 -Jan-2026\orangehrm_python_qa>run.bat
