# Defect Reports – SauceDemo (All Modules)

**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Test Accounts Used:** `problem_user`, `error_user` (Password: `secret_sauce`)  
**Reported By:** Person A — Vedant Parasrampuria (`1MS23IS144`) & Person B — Sriyash Roy (`1MS23IS123`)  

---

## Defect Summary

| Bug ID | Title | Module | Severity | Priority | Reported By | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `BUG-01` | All product images display the same dog image | Product Catalog | Major | High | Person A | Open |
| `BUG-02` | Product sorting dropdown fails to sort items | Product Catalog | Major | High | Person A | Open |
| `BUG-03` | Clicking a product opens the wrong product detail page | Product Catalog | Critical | High | Person A | Open |
| `BUG-04` | Last Name field fails to accept input during Checkout | Checkout | Critical | High | Person B | Open |
| `BUG-05` | Remove button fails to remove item from cart | Shopping Cart | Major | High | Person B | Open |
| `BUG-06` | Finish button fails to complete order on Checkout Overview | Checkout | Critical | High | Person B | Open |

---

## Detailed Defect Reports

### BUG-01: All product images display the same dog image

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-01` |
| **Title** | All product images on the Product Catalog page display the same dog image |
| **Module** | Login / Product Catalog |
| **Severity** | Major |
| **Priority** | High |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | [BUG-01_wrong_product_images.png](../07_Screenshots/BUG-01_wrong_product_images.png) |

**Steps to Reproduce:**
1. Navigate to `https://www.saucedemo.com`.
2. Enter Username `problem_user` and Password `secret_sauce`.
3. Click the **Login** button to open the Product Catalog (`/inventory.html`).
4. Observe the thumbnail images displayed for all 6 products.

**Expected Result:**  
Each product card should display the image corresponding to its specific item (e.g., Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket, Onesie, Red T-Shirt).

**Actual Result:**  
Every product card displays the exact same dog image instead of its respective product photograph.

---

### BUG-02: Product sorting dropdown fails to sort items

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-02` |
| **Title** | Product sorting dropdown fails to sort catalog items for `problem_user` |
| **Module** | Product Catalog |
| **Severity** | Major |
| **Priority** | High |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | Manual screenshot pending (`07_Screenshots/` currently contains automated captures for `BUG-01` and `BUG-04`) |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `problem_user` / `secret_sauce`.
2. On the Product Catalog page, locate the sorting dropdown (default: `Name (A to Z)`).
3. Select `Name (Z to A)`, `Price (low to high)`, or `Price (high to low)`.
4. Observe the order of products displayed on the page.

**Expected Result:**  
Products should reorder immediately to match the selected sorting criteria (alphabetically A–Z / Z–A or by price low–high / high–low).

**Actual Result:**  
The product list fails to sort and remains stuck in its initial order regardless of the selected dropdown option.

---

### BUG-03: Clicking a product opens the wrong product detail page

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-03` |
| **Title** | Clicking a product title or image opens an incorrect product detail page |
| **Module** | Product Catalog |
| **Severity** | Critical |
| **Priority** | High |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | Manual screenshot pending (`07_Screenshots/` currently contains automated captures for `BUG-01` and `BUG-04`) |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `problem_user` / `secret_sauce`.
2. On the Product Catalog page, click on the product title or image for **Sauce Labs Backpack**.
3. Observe the product name, description, and price displayed on the opened product detail page.

**Expected Result:**  
The application should open the detail page for **Sauce Labs Backpack** (`$29.99`) matching the clicked item.

**Actual Result:**  
The application navigates to a different product's detail page (mismatched product title, description, and price), preventing the user from inspecting the intended item.

---

### BUG-04: Last Name field fails to accept input during Checkout

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-04` |
| **Title** | Last Name field fails to accept input and overwrites First Name for `problem_user` |
| **Module** | Checkout |
| **Severity** | Critical |
| **Priority** | High |
| **Test Account** | `problem_user` |
| **Reported By** | Person B — Sriyash Roy (`1MS23IS123`) |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | [BUG-04_checkout_lastname_bug.png](../07_Screenshots/BUG-04_checkout_lastname_bug.png) |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `problem_user` / `secret_sauce`.
2. Add any item to the cart, open the Shopping Cart (`/cart.html`), and click **Checkout**.
3. On Checkout Step One (`/checkout-step-one.html`), enter `Sriyash` in **First Name**, attempt to type `Roy` in **Last Name**, and enter `560054` in **Postal Code**.
4. Click **Continue**.

**Expected Result:**  
Each field retains its entered value (`First Name = Sriyash`, `Last Name = Roy`, `Postal Code = 560054`) and clicking **Continue** advances to Checkout Overview (`/checkout-step-two.html`).

**Actual Result:**  
Typing in the **Last Name** field modifies/overwrites the **First Name** field while **Last Name** remains empty, causing clicking **Continue** to fail with *"Error: Last Name is required"* and blocking checkout.

---

### BUG-05: Remove button fails to remove item from cart

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-05` |
| **Title** | Clicking the **Remove** button fails to remove an added item for `error_user` |
| **Module** | Shopping Cart |
| **Severity** | Major |
| **Priority** | High |
| **Test Account** | `error_user` |
| **Reported By** | Person B — Sriyash Roy (`1MS23IS123`) |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | Manual screenshot pending (`07_Screenshots/` currently contains automated captures for `BUG-01` and `BUG-04`) |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `error_user` / `secret_sauce`.
2. Click **Add to cart** on **Sauce Labs Backpack** (`1` item appears on the cart badge).
3. Attempt to remove the item by clicking **Remove** (on the catalog or inside the cart workflow).

**Expected Result:**  
The selected item is removed from the cart, the cart badge count decrements to `0` (disappears), and the button reverts to **Add to cart**.

**Actual Result:**  
Clicking **Remove** fails to remove **Sauce Labs Backpack** from the cart; the item remains stuck in the cart and the cart badge stays at `1`.

---

### BUG-06: Finish button fails to complete order on Checkout Overview

| Field | Details |
| :--- | :--- |
| **Bug ID** | `BUG-06` |
| **Title** | Clicking **Finish** on Checkout Overview fails to complete the order for `error_user` |
| **Module** | Checkout |
| **Severity** | Critical |
| **Priority** | High |
| **Test Account** | `error_user` |
| **Reported By** | Person B — Sriyash Roy (`1MS23IS123`) |
| **Environment** | Google Chrome (Desktop), Windows / macOS, `https://www.saucedemo.com` |
| **Screenshot** | Manual screenshot pending (`07_Screenshots/` currently contains automated captures for `BUG-01` and `BUG-04`) |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `error_user` / `secret_sauce`.
2. Add an item (e.g., **Sauce Labs Bike Light**) to the cart and open `/cart.html`.
3. Click **Checkout**, fill in First Name, Last Name, and Postal Code, and click **Continue** to reach Checkout Overview (`/checkout-step-two.html`).
4. Click the **Finish** button.

**Expected Result:**  
The order is submitted, the user is redirected to `/checkout-complete.html`, and the confirmation message *"Thank you for your order!"* is displayed.

**Actual Result:**  
Clicking **Finish** fails to complete the purchase; the user remains stuck on `/checkout-step-two.html` and no order confirmation is displayed.
