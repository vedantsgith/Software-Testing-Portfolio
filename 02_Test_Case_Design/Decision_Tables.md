# Decision Table Testing – SauceDemo Login Module

**Technique:** Decision Table Testing (Black-Box Testing)  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Module Covered:** Login Module  

> **Viva Summary:** Decision Table Testing captures complex combinations of input conditions and maps each distinct combination (Rule) to its expected system action. It ensures no edge-case combination of credentials, locked accounts, or empty fields is missed.

---

## 1. Conditions & Actions Legend

### Conditions
- **C1 – Username Entered:** Whether the Username field is non-empty (`Yes` / `No`)
- **C2 – Username Status:** Whether the entered Username is a valid active account (`Active`), a locked-out account (`Locked`), or unrecognized (`Invalid`)
- **C3 – Password Entered:** Whether the Password field is non-empty (`Yes` / `No`)
- **C4 – Password Valid:** Whether the entered Password matches `secret_sauce` (`Yes` / `No`)

### Actions
- **A1:** Grant access and redirect to Product Catalog (`/inventory.html`)
- **A2:** Display error: *Username is required*
- **A3:** Display error: *Password is required*
- **A4:** Display error: *User has been locked out*
- **A5:** Display error: *Username and password do not match any user*

*(Note: `—` indicates a **Don't Care** condition where that value does not change the outcome.)*

---

## 2. Login Decision Table

| Conditions / Actions | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C1: Username Entered?** | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| **C2: Username Status** | Active | Active | Active | Locked | Locked | Invalid | `—` | `—` |
| **C3: Password Entered?** | Yes | Yes | No | Yes | Yes | Yes | Yes | No |
| **C4: Password Valid?** | Yes | No | `—` | Yes | No | `—` | `—` | `—` |
| **A1: Login Success (Redirect)** | **X** | | | | | | | |
| **A2: Error – Username Required** | | | | | | | **X** | **X** |
| **A3: Error – Password Required** | | | **X** | | | | | |
| **A4: Error – User Locked Out** | | | | **X** | | | | |
| **A5: Error – Credentials Mismatch** | | **X** | | | **X** | **X** | | |

---

## 3. Resulting Test Cases

Each rule in the Decision Table maps directly to a concrete test case below:

| Test Case ID | Rule | Test Condition Summary | Input Data (Username / Password) | Expected Result |
| :--- | :---: | :--- | :--- | :--- |
| `TC_DT_LOG_01` | **R1** | Valid active username + Valid password | `standard_user` / `secret_sauce` | **A1:** Login succeeds and user is navigated to the Product Catalog page. |
| `TC_DT_LOG_02` | **R2** | Valid active username + Invalid password | `standard_user` / `wrong_pass` | **A5:** Login fails; error message indicates username and password do not match any user. |
| `TC_DT_LOG_03` | **R3** | Valid active username + Empty password | `standard_user` / `""` | **A3:** Login fails; error message indicates Password is required. |
| `TC_DT_LOG_04` | **R4** | Locked-out username + Valid password | `locked_out_user` / `secret_sauce` | **A4:** Login fails; error message indicates the user has been locked out. |
| `TC_DT_LOG_05` | **R5** | Locked-out username + Invalid password | `locked_out_user` / `wrong_pass` | **A5:** Login fails; error message indicates username and password do not match any user. |
| `TC_DT_LOG_06` | **R6** | Invalid username + Valid password | `invalid_user` / `secret_sauce` | **A5:** Login fails; error message indicates username and password do not match any user. |
| `TC_DT_LOG_07` | **R6** | Invalid username + Invalid password | `invalid_user` / `wrong_pass` | **A5:** Login fails; error message indicates username and password do not match any user. |
| `TC_DT_LOG_08` | **R7** | Empty username + Valid password | `""` / `secret_sauce` | **A2:** Login fails; error message indicates Username is required. |
| `TC_DT_LOG_09` | **R7** | Empty username + Invalid password | `""` / `wrong_pass` | **A2:** Login fails; error message indicates Username is required. |
| `TC_DT_LOG_10` | **R8** | Empty username + Empty password | `""` / `""` | **A2:** Login fails; error message indicates Username is required. |
