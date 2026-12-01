# Test Execution Log – Login & Product Catalog Modules

**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Modules Covered:** Login, Product Catalog  
**Test Design Sources:** [Equivalence_Partitioning.md](../02_Test_Case_Design/Equivalence_Partitioning.md), [Decision_Tables.md](../02_Test_Case_Design/Decision_Tables.md)  
**Test Environment:** Google Chrome (Desktop), Windows / macOS  

---

## Execution Summary

| Metric | Count |
| :--- | :---: |
| **Total Test Cases Executed** | 28 |
| **Passed** | 25 |
| **Failed** | 3 |
| **Pass Rate** | 89.3% |

---

## Test Execution Table

| Test Case ID | Module | Test Scenario | Expected Result | Actual Result | Status | Executed By |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `TC_EP_LOG_01` | Login | Valid active username (`standard_user`) + valid password (`secret_sauce`) | Login succeeds and redirects to the Product Catalog page (`/inventory.html`). | Logged in successfully and redirected to `/inventory.html`. | **Pass** | Person A |
| `TC_EP_LOG_02` | Login | Unregistered username (`unknown_user`) + valid password (`secret_sauce`) | Login fails; error displayed stating username and password do not match any user. | Error banner displayed: *"Username and password do not match any user in this service"*. | **Pass** | Person A |
| `TC_EP_LOG_03` | Login | Locked-out username (`locked_out_user`) + valid password (`secret_sauce`) | Login fails; error displayed stating the user has been locked out. | Error banner displayed: *"Sorry, this user has been locked out."* | **Pass** | Person A |
| `TC_EP_LOG_04` | Login | Empty username (`""`) + valid password (`secret_sauce`) | Login fails; error displayed stating Username is required. | Error banner displayed: *"Username is required"*. | **Pass** | Person A |
| `TC_EP_LOG_05` | Login | Case-mismatched username (`STANDARD_USER`) + valid password (`secret_sauce`) | Login fails; error displayed stating username and password do not match any user. | Error banner displayed: *"Username and password do not match any user in this service"*. | **Pass** | Person A |
| `TC_EP_LOG_06` | Login | Valid username (`standard_user`) + invalid password (`wrong_password`) | Login fails; error displayed stating username and password do not match any user. | Error banner displayed: *"Username and password do not match any user in this service"*. | **Pass** | Person A |
| `TC_EP_LOG_07` | Login | Valid username (`standard_user`) + empty password (`""`) | Login fails; error displayed stating Password is required. | Error banner displayed: *"Password is required"*. | **Pass** | Person A |
| `TC_EP_LOG_08` | Login | Valid username (`standard_user`) + case-mismatched password (`SECRET_SAUCE`) | Login fails; error displayed stating username and password do not match any user. | Error banner displayed: *"Username and password do not match any user in this service"*. | **Pass** | Person A |
| `TC_EP_LOG_09` | Login | Empty username (`""`) + empty password (`""`) | Login fails; error displayed stating Username is required. | Error banner displayed: *"Username is required"*. | **Pass** | Person A |
| `TC_DT_LOG_01` | Login | Decision Table R1: Valid active user (`standard_user`) + valid password | Login succeeds and redirects to `/inventory.html`. | Redirected to Product Catalog page (`/inventory.html`). | **Pass** | Person A |
| `TC_DT_LOG_02` | Login | Decision Table R2: Valid active user (`standard_user`) + invalid password | Login fails; credentials mismatch error displayed. | Credentials mismatch error displayed as expected. | **Pass** | Person A |
| `TC_DT_LOG_03` | Login | Decision Table R3: Valid active user (`standard_user`) + empty password | Login fails; Password is required error displayed. | *"Password is required"* error displayed. | **Pass** | Person A |
| `TC_DT_LOG_04` | Login | Decision Table R4: Locked-out user (`locked_out_user`) + valid password | Login fails; user locked out error displayed. | *"Sorry, this user has been locked out."* error displayed. | **Pass** | Person A |
| `TC_DT_LOG_05` | Login | Decision Table R5: Locked-out user (`locked_out_user`) + invalid password | Login fails; credentials mismatch error displayed. | Credentials mismatch error displayed as expected. | **Pass** | Person A |
| `TC_DT_LOG_06` | Login | Decision Table R6: Invalid username (`invalid_user`) + valid password | Login fails; credentials mismatch error displayed. | Credentials mismatch error displayed as expected. | **Pass** | Person A |
| `TC_DT_LOG_07` | Login | Decision Table R6: Invalid username (`invalid_user`) + invalid password | Login fails; credentials mismatch error displayed. | Credentials mismatch error displayed as expected. | **Pass** | Person A |
| `TC_DT_LOG_08` | Login | Decision Table R7: Empty username + valid password | Login fails; Username is required error displayed. | *"Username is required"* error displayed. | **Pass** | Person A |
| `TC_DT_LOG_09` | Login | Decision Table R7: Empty username + invalid password | Login fails; Username is required error displayed. | *"Username is required"* error displayed. | **Pass** | Person A |
| `TC_DT_LOG_10` | Login | Decision Table R8: Empty username + empty password | Login fails; Username is required error displayed. | *"Username is required"* error displayed. | **Pass** | Person A |
| `TC_EP_SRT_01` | Product Catalog | (`standard_user`) Sort products by `Name (A to Z)` | Products ordered alphabetically A to Z. | Products displayed from *Sauce Labs Backpack* to *Test.allTheThings() T-Shirt (Red)*. | **Pass** | Person A |
| `TC_EP_SRT_02` | Product Catalog | (`standard_user`) Sort products by `Name (Z to A)` | Products ordered reverse-alphabetically Z to A. | Products displayed from *Test.allTheThings() T-Shirt (Red)* to *Sauce Labs Backpack*. | **Pass** | Person A |
| `TC_EP_SRT_03` | Product Catalog | (`standard_user`) Sort products by `Price (low to high)` | Products ordered from lowest price (`$7.99`) to highest (`$49.99`). | Products sorted accurately from `$7.99` to `$49.99`. | **Pass** | Person A |
| `TC_EP_SRT_04` | Product Catalog | (`standard_user`) Sort products by `Price (high to low)` | Products ordered from highest price (`$49.99`) to lowest (`$7.99`). | Products sorted accurately from `$49.99` to `$7.99`. | **Pass** | Person A |
| `TC_EP_SRT_05` | Product Catalog | (`standard_user`) Select tampered sort value (`rating_desc`) via DevTools | Application handles unsupported option gracefully without crashing. | No crash or UI breakage; product order remained unchanged. | **Pass** | Person A |
| `TC_EP_SRT_06` | Product Catalog | (`standard_user`) Select empty sort value (`""`) via DevTools | Application handles empty option gracefully without breaking UI state. | No crash; catalog remained intact in current order. | **Pass** | Person A |
| `TC_CAT_PROB_01` | Product Catalog | (`problem_user`) Verify product thumbnail images on Product Catalog page | Each product displays its unique, matching product image. | All 6 products display the exact same dog image instead of actual product images (`BUG-01`). | **Fail** | Person A |
| `TC_CAT_PROB_02` | Product Catalog | (`problem_user`) Change Product Sorting dropdown (`Name (Z to A)`, `Price (low to high)`, `Price (high to low)`) | Product list reorders dynamically according to the selected sort option. | Dropdown selection reverts/ignores input and product order fails to sort (`BUG-02`). | **Fail** | Person A |
| `TC_CAT_PROB_03` | Product Catalog | (`problem_user`) Click a product title/image (e.g., *Sauce Labs Backpack*) to open its detail page | Opens the detail page matching the clicked product (*Sauce Labs Backpack*). | Redirects to the wrong product detail page (*Sauce Labs Fleece Jacket* / mismatched item ID) (`BUG-03`). | **Fail** | Person A |
