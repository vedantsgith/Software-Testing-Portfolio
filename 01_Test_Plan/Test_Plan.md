# Master Test Plan – SauceDemo (Online Shopping Application)

**Application Under Test (AUT):** [SauceDemo](https://www.saucedemo.com)  
**Subject:** Software Testing  
**Prepared By:** Vedant Parasrampuria (`1MS23IS144`) & Sriyash Roy (`1MS23IS123`)  

---

## 1. Introduction & Objective

### 1.1 Introduction
This Test Plan defines the testing approach, scope, environment, techniques, team responsibilities, and quality gates for testing **SauceDemo** (`https://www.saucedemo.com`), a web-based e-commerce demo application (Swag Labs). It serves as a structured blueprint for both manual and automated testing activities across the application's core shopping workflows.

### 1.2 Objectives
- Verify that the end-to-end online shopping workflow (Login → Browse/Sort → Cart → Checkout) works accurately as expected.
- Validate both positive (happy path) and negative (error handling, invalid input, locked account) scenarios across all four modules.
- Apply formal black-box test design techniques (**Equivalence Partitioning**, **Boundary Value Analysis**, **Decision Tables**, and **State Transition Testing**) to achieve thorough input and workflow coverage.
- Automate key regression and end-to-end flows using **Python + Selenium** for repeatable verification.
- Identify, log, and track defects with clear severity, priority, and visual evidence (screenshots).

---

## 2. Scope

### 2.1 In-Scope
Testing covers functional, UI, and input validation behavior for the following four core modules:

| Module | Key Features Tested |
| :--- | :--- |
| **Login** | Valid login (`standard_user`), locked-out user (`locked_out_user`), invalid credentials, empty username/password validation, error messages, and session logout. |
| **Product Catalog & Sorting** | Product list display (name, description, price, image), sorting options (Name A–Z, Name Z–A, Price Low–High, Price High–Low), viewing product detail pages, and adding/removing items from the catalog. |
| **Shopping Cart** | Cart badge count updates, viewing added items, verifying item names/prices/quantities, removing items from the cart, continuing shopping, and proceeding to checkout. |
| **Checkout** | Checkout Step One form validation (First Name, Last Name, Postal Code), Cancel navigation, Checkout Step Two order summary (item total, tax, final total), Finish action, and order confirmation page. |

### 2.2 Out-of-Scope
The following activities are excluded from this testing cycle:
- **Load / Performance Testing:** Stress, spike, or concurrent-user load benchmarking (e.g., JMeter/Locust).
- **Real Payment Gateways:** Actual financial transactions, credit card processing, or third-party payment integrations (SauceDemo is a simulated storefront without live payment processing).
- **Backend / Database & Security Penetration Testing:** Direct server/database verification or vulnerability scanning.
- **Mobile Native App Testing:** Testing is focused on desktop web browser access.

---

## 3. Test Environment

| Component | Specification |
| :--- | :--- |
| **Application URL** | `https://www.saucedemo.com` |
| **Web Browser** | Google Chrome (Latest stable version) |
| **Operating System** | Windows / macOS |
| **Automation Stack** | Python 3.x + Selenium WebDriver |
| **Test Data / Accounts** | Built-in SauceDemo accounts (`standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user`) with shared password `secret_sauce` |
| **Documentation & Evidence** | Markdown artifacts, CSV/spreadsheet logs (if applicable), and browser screenshots (`07_Screenshots/`) |

---

## 4. Test Strategy

A **hybrid testing strategy** combining **Manual Testing** (for exploratory validation and black-box technique design) and **Automated Testing** (for repeatable end-to-end execution) is used.

### 4.1 Manual Testing Techniques

| Technique | Purpose | Where Applied |
| :--- | :--- | :--- |
| **Equivalence Partitioning (EP)** | Divides input data into valid and invalid classes so representative values from each class are tested without redundant cases. | Login credentials (valid, invalid, locked, empty), Checkout form fields, and Product sorting categories. |
| **Boundary Value Analysis (BVA)** | Tests minimum, maximum, and edge-case values where input errors commonly occur. | Checkout input lengths (empty/1-char/long strings, postal code boundaries) and cart item counts (0 items, 1 item, all 6 items). |
| **Decision Table Testing** | Maps combinations of conditions (inputs/states) to expected system actions in a clear rule matrix. | Login authentication combinations (valid/invalid/empty username × password × account status) and Checkout form field combinations. |
| **State Transition Testing** | Verifies valid and invalid state changes triggered by user actions across the application lifecycle. | Shopping Cart & Order lifecycle (`Logged Out` → `Logged In / Catalog` → `Items in Cart` → `Checkout Info` → `Checkout Overview` → `Order Complete`). |

### 4.2 Automated Testing (Python + Selenium)
- **Tooling:** Python with `selenium` WebDriver running on Google Chrome.
- **Automation Scope:** End-to-end smoke and regression tests covering Login, Product Sorting, Add/Remove Cart items, and full Checkout completion.
- **Assertions & Evidence:** Automated checks verify page URLs, UI text, cart badge counts, price totals, and error banners, capturing screenshots on key steps or failures.

---

## 5. Roles & Responsibilities

| Team Member | Role | Assigned Responsibilities |
| :--- | :--- | :--- |
| **Person A** — Vedant Parasrampuria (`1MS23IS144`) | Test Lead & Functional Tester | • Authoring the **Test Plan** (`01_Test_Plan/Test_Plan.md`)<br>• Testing **Login** and **Product Catalog & Sorting** modules<br>• Designing **Equivalence Partitioning (EP)** and **Decision Table** test artifacts<br>• Compiling **Final Reports** (Test Summary Report & `Conclusion.md`) |
| **Person B** — Sriyash Roy (`1MS23IS123`) | Automation & Functional Tester | • Testing **Shopping Cart** and **Checkout** modules<br>• Designing **Boundary Value Analysis (BVA)** and **State Transition** test artifacts<br>• Developing and executing **Selenium Automation** scripts (Python)<br>• Capturing and organizing **Screenshots** (`07_Screenshots/`) for execution proof and defects |

*(Both members collaborate on reviewing test cases, logging defects in `05_Defect_Reports/`, and verifying fixes/behavior across test personas.)*

---

## 6. Entry and Exit Criteria

### 6.1 Entry Criteria
Testing begins only when all of the following conditions are met:
1. The SauceDemo application (`https://www.saucedemo.com`) is live, reachable, and responsive in Google Chrome.
2. Required test environment tools (Google Chrome, Python, and Selenium WebDriver) are installed and verified.
3. Test user accounts (`standard_user`, `locked_out_user`, etc.) and test data are available.
4. High-level test scenarios and test cases are reviewed and ready for execution.

### 6.2 Exit Criteria
Testing is considered complete when all of the following conditions are satisfied:
1. **100% of planned test cases** across all four in-scope modules (Login, Product Catalog, Shopping Cart, Checkout) have been executed.
2. Automated Selenium test scripts execute cleanly and produce verifiable results.
3. All discovered defects are logged in `05_Defect_Reports/` with reproduction steps, severity, priority, and supporting screenshots in `07_Screenshots/`.
4. Execution logs, Test Summary Report, and `Conclusion.md` are completed and reviewed by both team members.
