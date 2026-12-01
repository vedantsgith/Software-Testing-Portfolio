# State Transition Testing – SauceDemo Order Flow

**Technique:** State Transition Testing (Black-Box Testing)  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Modules Covered:** End-to-End Shopping Cart & Checkout Order Lifecycle  

> **Viva Summary:** State Transition Testing models the application as a finite set of states and verifies that user actions (events) move the system into the expected next state, while invalid actions are blocked or keep the system in a safe error state.

---

## 1. Order Flow State Diagram

```mermaid
stateDiagram-v2
    [*] --> LoggedOut
    LoggedOut --> LoggedOut : Invalid / Locked Credentials
    LoggedOut --> LoggedIn : Valid Login (standard_user)

    LoggedIn --> LoggedOut : Logout
    LoggedIn --> ItemAdded : Add Item to Cart
    LoggedIn --> Cart : Click Cart Icon (Empty)

    ItemAdded --> LoggedIn : Remove All Items
    ItemAdded --> Cart : Click Cart Icon

    Cart --> LoggedIn : Continue Shopping (Empty Cart)
    Cart --> ItemAdded : Continue Shopping (Items in Cart)
    Cart --> CheckoutInfo : Click Checkout

    CheckoutInfo --> Cart : Click Cancel
    CheckoutInfo --> CheckoutInfo : Submit Incomplete Form (Validation Error)
    CheckoutInfo --> CheckoutOverview : Submit Valid Customer Info

    CheckoutOverview --> ItemAdded : Click Cancel (Returns to Catalog)
    CheckoutOverview --> OrderComplete : Click Finish

    OrderComplete --> LoggedIn : Click Back Home (Cart Reset)
    OrderComplete --> [*]
```

---

## 2. State Transition Table

| Transition ID | Current State | Event / User Action | Guard / Condition | Next State | Expected System Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ST_01` | `Logged Out` | Enter credentials & click **Login** | Valid active user (`standard_user`) | `Logged In` | Authenticates user and loads Product Catalog (`/inventory.html`). |
| `ST_02` | `Logged Out` | Enter credentials & click **Login** | Invalid or locked credentials | `Logged Out` | Remains on Login page and displays an error banner. |
| `ST_03` | `Logged In` | Click **Add to cart** on a product | At least 1 item selected | `Item Added` | Button changes to **Remove**; cart badge count increments. |
| `ST_04` | `Item Added` | Click **Remove** on all added items | Cart item count becomes `0` | `Logged In` | Button reverts to **Add to cart**; cart badge disappears. |
| `ST_05` | `Item Added` | Click **Cart** icon | Items present in cart | `Cart` | Navigates to `/cart.html` displaying added items and quantities. |
| `ST_06` | `Cart` | Click **Continue Shopping** | Items still in cart | `Item Added` | Returns to Product Catalog with cart badge preserved. |
| `ST_07` | `Cart` | Click **Checkout** | User clicks Checkout button | `Checkout Info` | Navigates to Checkout Step One (`/checkout-step-one.html`). |
| `ST_08` | `Checkout Info` | Click **Cancel** | On Checkout Step One | `Cart` | Returns to `/cart.html` without losing cart items. |
| `ST_09` | `Checkout Info` | Click **Continue** | One or more fields empty | `Checkout Info` | Stays on Step One and displays field-required validation error. |
| `ST_10` | `Checkout Info` | Fill First Name, Last Name, Postal Code & click **Continue** | All fields valid & non-empty | `Checkout Overview` | Navigates to `/checkout-step-two.html` showing item total, tax, and final total. |
| `ST_11` | `Checkout Overview` | Click **Cancel** | On Checkout Step Two | `Item Added` | Cancels checkout and returns to Product Catalog with cart items intact. |
| `ST_12` | `Checkout Overview` | Click **Finish** | On Checkout Step Two | `Order Complete` | Completes order, navigates to `/checkout-complete.html`, and clears cart. |
| `ST_13` | `Order Complete` | Click **Back Home** | Order confirmed | `Logged In` | Returns to Product Catalog with empty cart (`0` items). |
| `ST_14` | `Logged In` | Open menu & click **Logout** | Active session | `Logged Out` | Ends session and redirects back to Login page. |

---

## 3. State Transition Test Cases

| Test Case ID | Transition(s) Covered | Test Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_ST_ORD_01` | `ST_01 → ST_03 → ST_05 → ST_07 → ST_10 → ST_12` | Complete end-to-end happy-path purchase (`standard_user`) from Login to Order Complete | User completes checkout smoothly and sees *"Thank you for your order!"* confirmation; cart resets to empty. |
| `TC_ST_ORD_02` | `ST_02` | Attempt login with invalid credentials (`standard_user` / `wrong_pass`) | System remains in `Logged Out` state and displays login error. |
| `TC_ST_ORD_03` | `ST_03 → ST_04` | Add 1 product to cart and then click **Remove** on the catalog page | System transitions `Logged In → Item Added → Logged In`; cart badge disappears. |
| `TC_ST_ORD_04` | `ST_05 → ST_06` | Open Cart with 1 item and click **Continue Shopping** | Navigates back to Product Catalog with cart badge `1` preserved. |
| `TC_ST_ORD_05` | `ST_07 → ST_08` | Proceed from Cart to Checkout Info and click **Cancel** | Returns to Cart (`/cart.html`) with selected items retained. |
| `TC_ST_ORD_06` | `ST_09` | Click **Continue** on Checkout Info with empty First Name / Last Name / Postal Code | Remains in `Checkout Info` state and displays required-field error. |
| `TC_ST_ORD_07` | `ST_10 → ST_11` | Reach Checkout Overview and click **Cancel** | Returns to Product Catalog (`/inventory.html`) with cart items retained. |
| `TC_ST_ORD_08` | `ST_12 → ST_13` | Complete order on Checkout Overview and click **Back Home** | Navigates from `Order Complete` to `Logged In` (Catalog) with empty cart. |
| `TC_ST_ORD_09` | `ST_14` | Open hamburger sidebar menu and click **Logout** | Session ends and user returns to `Logged Out` state on Login page. |
| `TC_ST_ORD_10` | `Negative Guard` | Attempt direct URL access to `/cart.html` or `/checkout-step-one.html` while `Logged Out` | Access denied; redirected to Login page with authentication error message. |
