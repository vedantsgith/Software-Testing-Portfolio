# Test Execution Log – SauceDemo (All Modules)

**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Modules Covered:** Login, Product Catalog, Shopping Cart, Checkout  
**Test Design Sources:** [Equivalence_Partitioning.md](../02_Test_Case_Design/Equivalence_Partitioning.md), [Decision_Tables.md](../02_Test_Case_Design/Decision_Tables.md), [Boundary_Value_Analysis.md](../02_Test_Case_Design/Boundary_Value_Analysis.md), [State_Transition.md](../02_Test_Case_Design/State_Transition.md)  
**Test Environment:** Google Chrome (Desktop), Windows / macOS  

---

## Execution Summary

| Metric | Count |
| :--- | :---: |
| **Total Test Cases Executed** | 56 |
| **Passed** | 50 |
| **Failed** | 6 |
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
| `TC_BVA_CRT_01` | Shopping Cart | (`standard_user`) Open Shopping Cart with `0` items added (lower boundary) | Cart badge is hidden; Cart page lists `0` items and offers **Continue Shopping**. | No cart badge displayed; Cart page rendered empty with **Continue Shopping** button. | **Pass** | Person B |
| `TC_BVA_CRT_02` | Shopping Cart | (`standard_user`) Add `1` item, open Cart, and click **Remove** (return to `0` items) | Item is removed, cart becomes empty (`0` items), and cart badge disappears. | Item removed successfully and cart badge disappeared. | **Pass** | Person B |
| `TC_BVA_CRT_03` | Shopping Cart | (`standard_user`) Add `1` item (*Sauce Labs Backpack*) to cart (Min + 1 boundary) | Cart badge shows `1`; Cart page lists item with quantity `1` and price `$29.99`. | Cart badge displayed `1`; Cart page displayed accurate item name, quantity `1`, and `$29.99`. | **Pass** | Person B |
| `TC_BVA_CRT_04` | Shopping Cart | (`standard_user`) Add `5` items to cart (Max - 1 boundary) | Cart badge shows `5`; Cart page lists all 5 selected items with accurate prices. | Cart badge displayed `5`; all 5 selected items listed accurately in Cart. | **Pass** | Person B |
| `TC_BVA_CRT_05` | Shopping Cart | (`standard_user`) Add all `6` catalog items to cart (Max boundary) | Cart badge shows `6`; Cart page lists all 6 items and all buttons switch to **Remove**. | Cart badge displayed `6`; all 6 products appeared accurately in Cart. | **Pass** | Person B |
| `TC_BVA_CHK_01` | Checkout | (`standard_user`) Submit Checkout Step One with empty First Name (`0` chars) | Navigation blocked; First Name required validation error displayed. | Blocked navigation and displayed *"Error: First Name is required"*. | **Pass** | Person B |
| `TC_BVA_CHK_02` | Checkout | (`standard_user`) Submit Checkout Step One with `1`-char First Name (`"A"`) | Validation passes; navigates to Checkout Overview (`/checkout-step-two.html`). | Accepted `1`-character First Name and navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_BVA_CHK_03` | Checkout | (`standard_user`) Submit Checkout Step One with `120`-char First Name | Field accepts long string without crash/overflow; navigates to Checkout Overview. | Accepted long input cleanly without UI breakage; navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_BVA_CHK_04` | Checkout | (`standard_user`) Submit Checkout Step One with empty Last Name (`0` chars) | Navigation blocked; Last Name required validation error displayed. | Blocked navigation and displayed *"Error: Last Name is required"*. | **Pass** | Person B |
| `TC_BVA_CHK_05` | Checkout | (`standard_user`) Submit Checkout Step One with `1`-char Last Name (`"R"`) | Validation passes; navigates to Checkout Overview (`/checkout-step-two.html`). | Accepted `1`-character Last Name and navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_BVA_CHK_06` | Checkout | (`standard_user`) Submit Checkout Step One with `120`-char Last Name | Field accepts long string without crash; navigates to Checkout Overview. | Accepted long input cleanly; navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_BVA_CHK_07` | Checkout | (`standard_user`) Submit Checkout Step One with empty Postal Code (`0` chars) | Navigation blocked; Postal Code required validation error displayed. | Blocked navigation and displayed *"Error: Postal Code is required"*. | **Pass** | Person B |
| `TC_BVA_CHK_08` | Checkout | (`standard_user`) Submit Checkout Step One with `1`-char Postal Code (`"1"`) | Validation passes; navigates to Checkout Overview (`/checkout-step-two.html`). | Accepted `1`-character Postal Code and navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_BVA_CHK_09` | Checkout | (`standard_user`) Submit Checkout Step One with nominal Postal Code (`"560054"`) | Validation passes; navigates to Checkout Overview with accurate item total and tax. | Navigated to `/checkout-step-two.html` with accurate subtotal, tax, and total. | **Pass** | Person B |
| `TC_BVA_CHK_10` | Checkout | (`standard_user`) Submit Checkout Step One with `120`-char Postal Code | Field accepts long string without crash; navigates to Checkout Overview. | Accepted long input cleanly; navigated to `/checkout-step-two.html`. | **Pass** | Person B |
| `TC_ST_ORD_01` | Checkout | (`standard_user`) End-to-end happy path: Login → Add Item → Cart → Info → Overview → Finish | Completes order with *"Thank you for your order!"* confirmation and empties cart. | Order completed on `/checkout-complete.html` with confirmation message and empty cart. | **Pass** | Person B |
| `TC_ST_ORD_02` | Login | State transition `Logged Out → Logged Out` on invalid credentials (`wrong_pass`) | Remains in `Logged Out` state and displays error banner. | Remained on Login page and displayed credentials mismatch error. | **Pass** | Person B |
| `TC_ST_ORD_03` | Shopping Cart | State transition `Logged In → Item Added → Logged In` via **Add to cart** then **Remove** | Cart badge appears on add and disappears when item is removed. | Transitioned cleanly and cart badge disappeared after removal. | **Pass** | Person B |
| `TC_ST_ORD_04` | Shopping Cart | State transition `Cart → Item Added` via **Continue Shopping** button | Returns to Product Catalog with cart badge `1` preserved. | Returned to `/inventory.html` with cart badge `1` intact. | **Pass** | Person B |
| `TC_ST_ORD_05` | Checkout | State transition `Checkout Info → Cart` via **Cancel** button on Step One | Returns to `/cart.html` without losing selected items. | Returned to `/cart.html` with all cart items retained. | **Pass** | Person B |
| `TC_ST_ORD_06` | Checkout | State transition self-loop `Checkout Info → Checkout Info` on empty form submit | Remains on Step One and displays field-required validation error. | Stayed on `/checkout-step-one.html` and displayed validation error. | **Pass** | Person B |
| `TC_ST_ORD_07` | Checkout | State transition `Checkout Overview → Item Added` via **Cancel** on Step Two | Returns to Product Catalog (`/inventory.html`) with cart items retained. | Returned to `/inventory.html` with cart badge preserved. | **Pass** | Person B |
| `TC_ST_ORD_08` | Checkout | State transition `Order Complete → Logged In` via **Back Home** button | Returns to `/inventory.html` with empty cart (`0` items). | Navigated to `/inventory.html` with empty cart. | **Pass** | Person B |
| `TC_ST_ORD_09` | Shopping Cart | State transition `Logged In → Logged Out` via sidebar **Logout** link | Ends session and redirects back to Login page. | Session terminated and redirected to Login page. | **Pass** | Person B |
| `TC_ST_ORD_10` | Checkout | Negative guard: direct navigation to `/cart.html` or `/checkout-step-one.html` while `Logged Out` | Access denied; redirected to Login page with error message. | Redirected to Login page displaying access-denied error. | **Pass** | Person B |
| `TC_CHK_PROB_01` | Checkout | (`problem_user`) Enter First Name, Last Name, and Postal Code on Checkout Step One and click **Continue** | Last Name field accepts input and advances to Checkout Overview. | Typing in Last Name overwrites First Name / leaves Last Name empty; blocked with *"Error: Last Name is required"* (`BUG-04`). | **Fail** | Person B |
| `TC_CRT_ERR_01` | Shopping Cart | (`error_user`) Add *Sauce Labs Backpack* to cart and click **Remove** | Item is removed from cart and cart badge decrements to `0`. | Clicking **Remove** fails to remove the item from the cart/catalog and leaves item stuck (`BUG-05`). | **Fail** | Person B |
| `TC_CHK_ERR_01` | Checkout | (`error_user`) Proceed to Checkout Overview (`/checkout-step-two.html`) and click **Finish** | Order completes and redirects to Checkout Complete (`/checkout-complete.html`). | Clicking **Finish** fails to submit the order; page remains on Checkout Overview without confirmation (`BUG-06`). | **Fail** | Person B |
