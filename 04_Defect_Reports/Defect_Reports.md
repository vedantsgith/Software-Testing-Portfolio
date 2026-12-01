# Defect Reports – Login & Product Catalog Modules

**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Test Account Used:** `problem_user` (Password: `secret_sauce`)  
**Reported By:** Person A — Vedant Parasrampuria (`1MS23IS144`)  

---

## Defect Summary

| Bug ID | Title | Module | Severity | Priority | Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `BUG-01` | All product images display the same dog image | Product Catalog | Major | High | Open |
| `BUG-02` | Product sorting dropdown fails to sort items | Product Catalog | Major | High | Open |
| `BUG-03` | Clicking a product opens the wrong product detail page | Product Catalog | Critical | High | Open |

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
| **Screenshot** | [BUG-01 Screenshot](../07_Screenshots/BUG-01_wrong_product_images.png) *(placeholder)* |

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
| **Screenshot** | [BUG-02 Screenshot](../07_Screenshots/BUG-02_broken_product_sorting.png) *(placeholder)* |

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
| **Screenshot** | [BUG-03 Screenshot](../07_Screenshots/BUG-03_wrong_product_detail_page.png) *(placeholder)* |

**Steps to Reproduce:**
1. Log in to `https://www.saucedemo.com` using `problem_user` / `secret_sauce`.
2. On the Product Catalog page, click on the product title or image for **Sauce Labs Backpack**.
3. Observe the product name, description, and price displayed on the opened product detail page.

**Expected Result:**  
The application should open the detail page for **Sauce Labs Backpack** (`$29.99`) matching the clicked item.

**Actual Result:**  
The application navigates to a different product's detail page (mismatched product title, description, and price), preventing the user from inspecting the intended item.
