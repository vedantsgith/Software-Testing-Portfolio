# Test Summary Report – SauceDemo (Online Shopping Application)

**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Subject:** Software Testing  
**Prepared By:** Vedant Parasrampuria (`1MS23IS144`) & Sriyash Roy (`1MS23IS123`)  
**Test Environment:** Google Chrome, Windows, Python 3.12 + Selenium `4.54.0`  

---

## 1. Manual Test Execution Summary

All 56 test cases designed across **Equivalence Partitioning**, **Decision Tables**, **Boundary Value Analysis**, and **State Transition Testing** (plus defect-reproduction checks) are recorded in [Test_Execution_Log.md](../03_Test_Execution/Test_Execution_Log.md).

| Metric | Value |
| :--- | :---: |
| **Total Test Cases** | 56 |
| **Passed** | 50 |
| **Failed** | 6 |
| **Pass Percentage** | 89.3% (`50 / 56`) |

### Module-Wise Breakdown

| Module | Total | Passed | Failed | Pass % |
| :--- | :---: | :---: | :---: | :---: |
| **Login** | 20 | 20 | 0 | 100.0% |
| **Product Catalog** | 9 | 6 | 3 | 66.7% |
| **Shopping Cart** | 10 | 9 | 1 | 90.0% |
| **Checkout** | 17 | 15 | 2 | 88.2% |
| **Total** | **56** | **50** | **6** | **89.3%** |

*(Note: All `standard_user` functional, boundary, decision-table, and state-transition checks passed; the 6 failures occur specifically under the `problem_user` and `error_user` test personas.)*

---

## 2. Defect Summary (By Severity & Module)

A total of **6 defects** were logged in [Defect_Reports.md](../04_Defect_Reports/Defect_Reports.md).

### 2.1 Defects by Severity

| Severity | Count | Bug IDs |
| :--- | :---: | :--- |
| **Critical** | 3 | `BUG-03`, `BUG-04`, `BUG-06` |
| **Major** | 3 | `BUG-01`, `BUG-02`, `BUG-05` |
| **Minor** | 0 | — |
| **Trivial** | 0 | — |
| **Total Defects** | **6** | `BUG-01` – `BUG-06` |

### 2.2 Defect Register Overview

| Bug ID | Module | Test Persona | Severity | Priority | Screenshot Evidence |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `BUG-01` | Product Catalog | `problem_user` | Major | High | [BUG-01_wrong_product_images.png](../07_Screenshots/BUG-01_wrong_product_images.png) |
| `BUG-02` | Product Catalog | `problem_user` | Major | High | Pending manual capture |
| `BUG-03` | Product Catalog | `problem_user` | Critical | High | Pending manual capture |
| `BUG-04` | Checkout | `problem_user` | Critical | High | [BUG-04_checkout_lastname_bug.png](../07_Screenshots/BUG-04_checkout_lastname_bug.png) |
| `BUG-05` | Shopping Cart | `error_user` | Major | High | Pending manual capture |
| `BUG-06` | Checkout | `error_user` | Critical | High | Pending manual capture |

---

## 3. Automation Summary (Python + Selenium)

Automated browser tests were implemented in [test_saucedemo.py](../05_Test_Automation/test_saucedemo.py) using **Selenium WebDriver (`4.54.0`)** in headless Google Chrome and executed against `https://www.saucedemo.com`.

| Metric | Value |
| :--- | :---: |
| **Automated Test Functions Executed** | 4 |
| **Automated Checks Passed** | 4 / 4 (100%) |
| **Screenshots Captured** | 5 PNG files saved in `07_Screenshots/` |

### Automated Checks & Captured Evidence

| Test Function | Scenario Covered | Outcome | Screenshot Saved |
| :--- | :--- | :---: | :--- |
| `test_valid_login` | Valid login with `standard_user` / `secret_sauce` | **Passed** | [01_login_success.png](../07_Screenshots/01_login_success.png) |
| `test_invalid_login` | Invalid password error validation | **Passed** | [02_invalid_login_error.png](../07_Screenshots/02_invalid_login_error.png) |
| `test_add_to_cart_and_checkout` | Add item to cart and complete checkout (`Thank you for your order!`) | **Passed** | [03_checkout_complete.png](../07_Screenshots/03_checkout_complete.png) |
| `test_problem_user_bugs` | Reproduce & verify `BUG-01` (broken `sl-404` images) and `BUG-04` (Last Name input failure) | **Passed (Bugs Captured)** | [BUG-01_wrong_product_images.png](../07_Screenshots/BUG-01_wrong_product_images.png)<br>[BUG-04_checkout_lastname_bug.png](../07_Screenshots/BUG-04_checkout_lastname_bug.png) |

---

## 4. Overall Quality Assessment

- **Happy-Path Readiness (`standard_user`):** All core e-commerce workflows (Login, Catalog Sorting, Cart Management, and End-to-End Checkout) passed **100%**.
- **Defect Impact (`problem_user` & `error_user`):** Critical blockers (`BUG-03`, `BUG-04`, `BUG-06`) prevent accurate product inspection and order completion for affected personas and require fixes before a full multi-persona release sign-off.
