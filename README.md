# Software Testing Portfolio – SauceDemo (Online Shopping Application)

**Subject:** Software Testing  
**Application Under Test (AUT):** [SauceDemo](https://www.saucedemo.com)  

---

## Team Members

| Role | Name | USN / Roll No |
| :--- | :--- | :--- |
| **Person A** | Vedant Parasrampuria | 1MS23IS144 |
| **Person B** | Sriyash Roy | 1MS23IS123 |

---

## Objectives of the Testing Activity

- Verify that all core functional workflows of the SauceDemo web application behave according to expected e-commerce requirements.
- Validate positive, negative, and boundary test conditions across authentication, catalog browsing, cart management, and checkout flows.
- Identify, document, and track UI, functional, and validation defects across different test user personas (e.g., `standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user`).
- Ensure end-to-end traceability from test planning and scenario design through execution, defect reporting, and final test closure.
- Apply standard software testing artifacts, documentation practices, and quality assurance methodologies in a structured portfolio.

---

## Application Overview & Modules

**[SauceDemo](https://www.saucedemo.com)** (Swag Labs) is a sample e-commerce web application built for practicing manual and automated software testing. It simulates an online shopping workflow with multiple predefined user accounts designed to exhibit normal behavior as well as intentional functional, performance, and visual defects.

### Modules Covered

1. **Login**  
   Handles user authentication using a username and password. Validates valid credentials, locked-out accounts, invalid/empty inputs, and proper error message display before granting access to the store.

2. **Product Catalog**  
   Displays available products with names, descriptions, prices, and images. Supports sorting products (by name A–Z/Z–A and price low–high/high–low), viewing individual product detail pages, and adding or removing items directly from the catalog.

3. **Shopping Cart**  
   Manages selected items prior to purchase. Displays item quantities, descriptions, and prices, updates the cart badge count dynamically, allows removing items, and provides navigation back to shopping or forward to checkout.

4. **Checkout**  
   Executes the multi-step purchase flow: collecting customer shipping information (First Name, Last Name, Postal Code) with form validation, displaying an order overview with item total, tax, and final total, and confirming order completion.

---

## Repository Folder Structure

| Folder / File | Description |
| :--- | :--- |
| `01_Test_Plan/` | Master test plan outlining scope, test strategy, environment, roles, schedule, risks, and entry/exit criteria. |
| `02_Test_Scenarios/` | High-level test scenarios mapped to the Login, Product Catalog, Shopping Cart, and Checkout modules. |
| `03_Test_Cases/` | Detailed step-by-step test cases including preconditions, test data, expected results, and actual results. |
| `04_Test_Execution/` | Test execution logs, pass/fail status tracking, and module-wise execution results. |
| `05_Defect_Reports/` | Formal bug reports documenting defect IDs, severity, priority, reproduction steps, and resolution status. |
| `06_Test_Summary_Report/` | Final test metrics, coverage summary, defect analysis, and release readiness assessment. |
| `07_Screenshots/` | Visual evidence supporting test execution results and documented defects. |
| `Conclusion.md` | Final takeaways, key findings, challenges encountered, and overall reflections from the testing activity. |
