# Project Conclusion – SauceDemo Software Testing Portfolio

**Subject:** Software Testing  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Team Members:**  
- **Person A:** Vedant Parasrampuria (`1MS23IS144`)  
- **Person B:** Sriyash Roy (`1MS23IS123`)  

---

## 1. Summary of What We Tested

Our team planned, designed, executed, and documented end-to-end quality assurance testing for the **SauceDemo** web application across four core modules:

1. **Login Module:** Validated active user login (`standard_user`), locked-out user handling (`locked_out_user`), invalid credentials, case sensitivity, and required-field validations using **Equivalence Partitioning** and **Decision Table Testing**.
2. **Product Catalog & Sorting Module:** Tested all four sorting modes (`Name A–Z`, `Name Z–A`, `Price low–high`, `Price high–low`), product detail navigation, and image rendering, including negative DOM-tampering checks for the sort dropdown.
3. **Shopping Cart Module:** Applied **Boundary Value Analysis** (`0`, `1`, `5`, and `6` items) and verified dynamic cart badge updates, item removal, and **Continue Shopping** navigation.
4. **Checkout Module:** Verified **Boundary Value Analysis** across First Name, Last Name, and Postal Code (`0` chars, `1` char, nominal, and `120`-char inputs), along with the full **State Transition** lifecycle from `Logged Out` to `Order Complete`.

Across **56 documented test cases**, **50 passed (89.3%)** and **6 failed**, while our **4 automated Selenium checks** executed cleanly and captured **5 PNG screenshots** in `07_Screenshots/`.

---

## 2. Key Defects Uncovered

Testing beyond the `standard_user` happy path using `problem_user` and `error_user` exposed **6 defects** (`3 Critical`, `3 Major`):

- **`BUG-01` (Major – Product Catalog):** Under `problem_user`, all 6 catalog products display the same placeholder dog image (`sl-404`) instead of their actual product photos.
- **`BUG-02` (Major – Product Catalog):** Under `problem_user`, the product sorting dropdown fails to reorder items.
- **`BUG-03` (Critical – Product Catalog):** Under `problem_user`, clicking a product opens a mismatched product detail page.
- **`BUG-04` (Critical – Checkout):** Under `problem_user`, typing into the Checkout **Last Name** field overwrites **First Name** and leaves **Last Name** blank, blocking checkout with *"Error: Last Name is required"*.
- **`BUG-05` (Major – Shopping Cart):** Under `error_user`, clicking **Remove** fails to remove an added item from the cart.
- **`BUG-06` (Critical – Checkout):** Under `error_user`, clicking **Finish** on Checkout Overview fails to submit the order or navigate to the order confirmation page.

---

## 3. Learnings from Combining Manual Testing with Selenium Automation

1. **Structured Test Design Prevents Gaps:** Applying formal black-box techniques (**EP**, **BVA**, **Decision Tables**, and **State Transition Testing**) before executing tests ensured systematic coverage of invalid inputs, boundary lengths, and backward navigation flows (`Cancel`, `Continue Shopping`, `Logout`), rather than relying on ad-hoc clicking.
2. **Manual Exploratory Testing Excels at UX & Visual Defects:** Visual anomalies like broken product thumbnails (`BUG-01`) and mismatched detail-page content (`BUG-03`) are quickly spotted through human inspection and persona-based testing (`problem_user`, `error_user`).
3. **Selenium Automation Ensures Fast, Repeatable Regression & Evidence:** Writing [test_saucedemo.py](05_Test_Automation/test_saucedemo.py) with explicit `WebDriverWait` checks automated our core smoke suite and automatically captured timestamp-ready PNG screenshots in `07_Screenshots/`—eliminating manual screenshot effort and ensuring consistent regression verification.
4. **Complementary Strengths:** Manual testing defined *what* edge cases and state transitions matter most, while Selenium automation made verifying critical flows and reproducing bugs repeatable in seconds. Together, both approaches delivered a complete, traceable software testing portfolio from planning (`01_Test_Plan/`) through final closure (`06_Test_Reports/` & `Conclusion.md`).
