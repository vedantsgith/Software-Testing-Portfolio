# Boundary Value Analysis (BVA) – SauceDemo

**Technique:** Boundary Value Analysis (Black-Box Testing)  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Modules Covered:** Shopping Cart (Item Count) and Checkout (Customer Information Form)  

> **Viva Summary:** Boundary Value Analysis focuses on testing values at and around the edges (minimum, just above minimum, nominal, just below maximum, and maximum/over-limit) of input ranges, because defects frequently occur at boundary conditions.

---

## 1. Shopping Cart – Item Count Boundaries

SauceDemo displays **6** distinct products in the catalog. The valid cart item count ranges from `0` (empty cart) to `6` (all catalog products added).

### 1.1 Cart Item Count Boundary Analysis

| Boundary Type | Item Count | Description |
| :--- | :---: | :--- |
| **Lower Boundary (Min)** | `0` | Empty cart (no items added, or all added items removed) |
| **Just Above Min** | `1` | Single item added to cart |
| **Nominal** | `3` | Multiple items added to cart |
| **Just Below Max** | `5` | Five of six catalog products added |
| **Upper Boundary (Max)** | `6` | All six available catalog products added |

### 1.2 Cart Boundary Test Cases

| Test Case ID | Boundary Tested | Input / Action | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_BVA_CRT_01` | Min (`0` items) | Log in as `standard_user` with no items added and open Shopping Cart | Cart badge is not displayed; Cart page lists `0` items and allows returning via **Continue Shopping**. |
| `TC_BVA_CRT_02` | Min (`0` items after removal) | Add `1` item to cart, open Cart, and click **Remove** | Item is removed, cart becomes empty (`0` items), and the cart badge disappears. |
| `TC_BVA_CRT_03` | Min + 1 (`1` item) | Click **Add to cart** on 1 product (*Sauce Labs Backpack*) | Cart badge displays `1`; Cart page shows 1 item with quantity `1` and correct price (`$29.99`). |
| `TC_BVA_CRT_04` | Max - 1 (`5` items) | Click **Add to cart** on 5 different products | Cart badge displays `5`; Cart page lists all 5 selected items with accurate individual prices. |
| `TC_BVA_CRT_05` | Max (`6` items) | Click **Add to cart** on all 6 products in the catalog | Cart badge displays `6`; Cart page lists all 6 products and all catalog buttons show **Remove**. |

---

## 2. Checkout – Form Field Boundaries (Step One)

On the Checkout Information page (`/checkout-step-one.html`), three mandatory text fields are validated: **First Name**, **Last Name**, and **Postal Code**.

### 2.1 Checkout Input Boundaries

| Field | Lower Invalid (`0` chars) | Min Valid (`1` char) | Nominal Valid | Long Input (`100`+ chars) |
| :--- | :--- | :--- | :--- | :--- |
| **First Name** | `""` (Empty) | `"A"` | `"Vedant"` | 120-character string |
| **Last Name** | `""` (Empty) | `"S"` | `"Roy"` | 120-character string |
| **Postal Code** | `""` (Empty) | `"1"` | `"560054"` | 120-character alphanumeric string |

### 2.2 Checkout Form Boundary Test Cases

| Test Case ID | Field & Boundary | Input Data | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_BVA_CHK_01` | First Name: Empty (`0` chars) | First Name: `""`<br>Last Name: `Roy`<br>Postal Code: `560054` | Navigation blocked; error message displayed stating First Name is required. |
| `TC_BVA_CHK_02` | First Name: Min Valid (`1` char) | First Name: `A`<br>Last Name: `Roy`<br>Postal Code: `560054` | Validation passes; user proceeds to Checkout Overview (`/checkout-step-two.html`). |
| `TC_BVA_CHK_03` | First Name: Long String (`120` chars) | First Name: `A` repeated 120 times<br>Last Name: `Roy`<br>Postal Code: `560054` | Field accepts input without UI crash or layout overflow; proceeds to Checkout Overview. |
| `TC_BVA_CHK_04` | Last Name: Empty (`0` chars) | First Name: `Sriyash`<br>Last Name: `""`<br>Postal Code: `560054` | Navigation blocked; error message displayed stating Last Name is required. |
| `TC_BVA_CHK_05` | Last Name: Min Valid (`1` char) | First Name: `Sriyash`<br>Last Name: `R`<br>Postal Code: `560054` | Validation passes; user proceeds to Checkout Overview (`/checkout-step-two.html`). |
| `TC_BVA_CHK_06` | Last Name: Long String (`120` chars) | First Name: `Sriyash`<br>Last Name: `R` repeated 120 times<br>Postal Code: `560054` | Field accepts input without UI crash; proceeds to Checkout Overview. |
| `TC_BVA_CHK_07` | Postal Code: Empty (`0` chars) | First Name: `Sriyash`<br>Last Name: `Roy`<br>Postal Code: `""` | Navigation blocked; error message displayed stating Postal Code is required. |
| `TC_BVA_CHK_08` | Postal Code: Min Valid (`1` char) | First Name: `Sriyash`<br>Last Name: `Roy`<br>Postal Code: `1` | Validation passes; user proceeds to Checkout Overview (`/checkout-step-two.html`). |
| `TC_BVA_CHK_09` | Postal Code: Nominal Valid (`6` digits) | First Name: `Sriyash`<br>Last Name: `Roy`<br>Postal Code: `560054` | Validation passes; user proceeds to Checkout Overview with accurate item total and tax. |
| `TC_BVA_CHK_10` | Postal Code: Long String (`120` chars) | First Name: `Sriyash`<br>Last Name: `Roy`<br>Postal Code: `560054` repeated 20 times | Field accepts input without application crash; proceeds to Checkout Overview. |
