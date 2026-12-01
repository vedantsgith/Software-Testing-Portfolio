# Equivalence Partitioning (EP) – SauceDemo

**Technique:** Equivalence Partitioning (Black-Box Testing)  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Modules Covered:** Login (Username & Password) and Product Sorting Dropdown  

> **Viva Summary:** Equivalence Partitioning divides input data into logical groups (**partitions**) where all values in a group are expected to be treated the same way by the system. Selecting one representative value from each valid and invalid partition minimizes redundant test cases while maintaining high coverage.

---

## 1. Login Inputs (Username & Password)

### 1.1 Equivalence Partitions

| Input Field | Partition ID | Partition Type | Description | Representative Value |
| :--- | :--- | :--- | :--- | :--- |
| **Username** | `EP_USR_V1` | **Valid** | Registered active username (e.g., `standard_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user`) | `standard_user` |
| **Username** | `EP_USR_I1` | **Invalid** | Unregistered / non-existent username | `unknown_user` |
| **Username** | `EP_USR_I2` | **Invalid** | Locked-out account username (recognized account, access blocked) | `locked_out_user` |
| **Username** | `EP_USR_I3` | **Invalid** | Empty username field | `""` (blank) |
| **Username** | `EP_USR_I4` | **Invalid** | Case-sensitive mismatch or leading/trailing spaces | `STANDARD_USER` |
| **Password** | `EP_PWD_V1` | **Valid** | Valid password matching SauceDemo accounts | `secret_sauce` |
| **Password** | `EP_PWD_I1` | **Invalid** | Incorrect / mismatched password | `wrong_password` |
| **Password** | `EP_PWD_I2` | **Invalid** | Empty password field | `""` (blank) |
| **Password** | `EP_PWD_I3` | **Invalid** | Case-sensitive mismatch | `SECRET_SAUCE` |

---

### 1.2 Login Test Cases (Derived from Partitions)

| Test Case ID | Partition | Input Data | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_EP_LOG_01` | `EP_USR_V1` + `EP_PWD_V1` (Valid + Valid) | Username: `standard_user`<br>Password: `secret_sauce` | Login succeeds; user is redirected to the Product Catalog page. |
| `TC_EP_LOG_02` | `EP_USR_I1` + `EP_PWD_V1` (Invalid Username) | Username: `unknown_user`<br>Password: `secret_sauce` | Login fails; error message displayed stating username and password do not match any user. |
| `TC_EP_LOG_03` | `EP_USR_I2` + `EP_PWD_V1` (Locked-Out User) | Username: `locked_out_user`<br>Password: `secret_sauce` | Login fails; error message displayed stating the user has been locked out. |
| `TC_EP_LOG_04` | `EP_USR_I3` + `EP_PWD_V1` (Empty Username) | Username: `""`<br>Password: `secret_sauce` | Login fails; validation error displayed stating Username is required. |
| `TC_EP_LOG_05` | `EP_USR_I4` + `EP_PWD_V1` (Case-Sensitive Username) | Username: `STANDARD_USER`<br>Password: `secret_sauce` | Login fails; error message displayed stating username and password do not match any user. |
| `TC_EP_LOG_06` | `EP_USR_V1` + `EP_PWD_I1` (Invalid Password) | Username: `standard_user`<br>Password: `wrong_password` | Login fails; error message displayed stating username and password do not match any user. |
| `TC_EP_LOG_07` | `EP_USR_V1` + `EP_PWD_I2` (Empty Password) | Username: `standard_user`<br>Password: `""` | Login fails; validation error displayed stating Password is required. |
| `TC_EP_LOG_08` | `EP_USR_V1` + `EP_PWD_I3` (Case-Sensitive Password) | Username: `standard_user`<br>Password: `SECRET_SAUCE` | Login fails; error message displayed stating username and password do not match any user. |
| `TC_EP_LOG_09` | `EP_USR_I3` + `EP_PWD_I2` (Both Empty) | Username: `""`<br>Password: `""` | Login fails; validation error displayed stating Username is required. |

---

## 2. Product Sorting Dropdown

### 2.1 Equivalence Partitions

| Input Field | Partition ID | Partition Type | Description | Representative Value |
| :--- | :--- | :--- | :--- | :--- |
| **Sort Dropdown** | `EP_SRT_V1` | **Valid** | Alphabetical ascending sort | `Name (A to Z)` |
| **Sort Dropdown** | `EP_SRT_V2` | **Valid** | Alphabetical descending sort | `Name (Z to A)` |
| **Sort Dropdown** | `EP_SRT_V3` | **Valid** | Price ascending sort | `Price (low to high)` |
| **Sort Dropdown** | `EP_SRT_V4` | **Valid** | Price descending sort | `Price (high to low)` |
| **Sort Dropdown** | `EP_SRT_I1` | **Invalid** | Unsupported / tampered sort option value (via DOM/DevTools) | `rating_desc` |
| **Sort Dropdown** | `EP_SRT_I2` | **Invalid** | Empty / null sort option value (via DOM/DevTools) | `""` (empty value) |

> **Note:** Because the Product Sorting control is a `<select>` dropdown, the standard UI constrains users to the four valid partitions (`EP_SRT_V1`–`EP_SRT_V4`). Invalid partitions (`EP_SRT_I1`–`EP_SRT_I2`) are tested using browser DevTools / DOM inspection to verify graceful handling without application crashes.

---

### 2.2 Product Sorting Test Cases (Derived from Partitions)

| Test Case ID | Partition | Input Data | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_EP_SRT_01` | `EP_SRT_V1` (Valid) | Select `Name (A to Z)` | Products are ordered alphabetically from A to Z (e.g., *Sauce Labs Backpack* first, *Test.allTheThings() T-Shirt (Red)* last). |
| `TC_EP_SRT_02` | `EP_SRT_V2` (Valid) | Select `Name (Z to A)` | Products are ordered reverse-alphabetically from Z to A (e.g., *Test.allTheThings() T-Shirt (Red)* first, *Sauce Labs Backpack* last). |
| `TC_EP_SRT_03` | `EP_SRT_V3` (Valid) | Select `Price (low to high)` | Products are ordered by price ascending (lowest price `$7.99` first to highest price `$49.99` last). |
| `TC_EP_SRT_04` | `EP_SRT_V4` (Valid) | Select `Price (high to low)` | Products are ordered by price descending (highest price `$49.99` first to lowest price `$7.99` last). |
| `TC_EP_SRT_05` | `EP_SRT_I1` (Invalid – Tampered Value) | Modify dropdown option value to `rating_desc` via DevTools and trigger change | Application does not crash; product list remains unchanged or falls back safely without unhandled console errors. |
| `TC_EP_SRT_06` | `EP_SRT_I2` (Invalid – Empty Value) | Set dropdown value to `""` via DevTools and trigger change | Application does not crash; product list remains in current/default order without breaking UI state. |
