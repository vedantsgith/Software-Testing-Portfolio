"""Automated UI test suite for SauceDemo using Python and Selenium WebDriver."""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com"
SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "07_Screenshots"
WAIT_TIMEOUT = 10


def create_driver(headless: bool = True) -> webdriver.Chrome:
    """Initialize Chrome WebDriver with clean window size and disabled password popups."""
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    options.add_argument("--incognito")
    options.add_argument("--disable-gpu")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    try:
        # Prefer Selenium's built-in Selenium Manager
        return webdriver.Chrome(options=options)
    except Exception:
        service = Service(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)


def save_screenshot(driver: webdriver.Chrome, filename: str) -> Path:
    """Save a PNG screenshot into 07_Screenshots/ and return its path."""
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    filepath = SCREENSHOT_DIR / filename
    driver.save_screenshot(str(filepath))
    print(f"  [Screenshot saved] {filepath}")
    return filepath


def reset_session(driver: webdriver.Chrome) -> None:
    """Reset cookies and web storage, then navigate to the SauceDemo login page."""
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    driver.get(BASE_URL)
    WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.visibility_of_element_located((By.ID, "login-button"))
    )


def login(driver: webdriver.Chrome, username: str, password: str) -> None:
    """Fill in credentials and submit the SauceDemo login form."""
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    user_input = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    pass_input = driver.find_element(By.ID, "password")
    login_btn = driver.find_element(By.ID, "login-button")

    user_input.clear()
    user_input.send_keys(username)
    pass_input.clear()
    pass_input.send_keys(password)
    login_btn.click()


def test_valid_login(driver: webdriver.Chrome) -> None:
    """Verify standard_user logs in successfully and lands on Product Catalog."""
    print("\n[TEST 1] Valid login with standard_user / secret_sauce")
    reset_session(driver)
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(EC.url_contains("/inventory.html"))
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

    assert "/inventory.html" in driver.current_url, "Expected redirect to /inventory.html"
    save_screenshot(driver, "01_login_success.png")
    print("  [PASS] standard_user logged in successfully.")


def test_invalid_login(driver: webdriver.Chrome) -> None:
    """Verify wrong password displays the expected authentication error message."""
    print("\n[TEST 2] Invalid login with wrong password")
    reset_session(driver)
    login(driver, "standard_user", "wrong_password")

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    error_el = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    error_text = error_el.text.strip()
    expected_msg = "Username and password do not match any user"
    assert expected_msg in error_text, f"Unexpected error message: {error_text}"

    save_screenshot(driver, "02_invalid_login_error.png")
    print(f"  [PASS] Verified error message: '{error_text}'")


def test_add_to_cart_and_checkout(driver: webdriver.Chrome) -> None:
    """Verify full purchase flow from adding a product to 'Thank you for your order!'."""
    print("\n[TEST 3] Add product to cart & complete checkout (standard_user)")
    reset_session(driver)
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()

    badge = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge.text.strip() == "1", f"Expected cart badge '1', got '{badge.text}'"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("/cart.html"))
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

    wait.until(EC.url_contains("/checkout-step-one.html"))
    wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Sriyash")
    driver.find_element(By.ID, "last-name").send_keys("Roy")
    driver.find_element(By.ID, "postal-code").send_keys("560054")
    driver.find_element(By.ID, "continue").click()

    wait.until(EC.url_contains("/checkout-step-two.html"))
    wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()

    wait.until(EC.url_contains("/checkout-complete.html"))
    complete_header = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    ).text.strip()
    assert (
        complete_header == "Thank you for your order!"
    ), f"Expected 'Thank you for your order!', got '{complete_header}'"

    save_screenshot(driver, "03_checkout_complete.png")
    print(f"  [PASS] Checkout completed: '{complete_header}'")


def test_problem_user_bugs(driver: webdriver.Chrome) -> None:
    """Reproduce and capture BUG-01 (broken images) and BUG-04 (Last Name bug) via problem_user."""
    print("\n[TEST 4] Reproduce & capture bugs with problem_user")
    reset_session(driver)
    login(driver, "problem_user", "secret_sauce")

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(EC.url_contains("/inventory.html"))
    images = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".inventory_item_img img"))
    )
    img_srcs = [img.get_attribute("src") for img in images]
    unique_srcs = set(img_srcs)
    assert len(unique_srcs) == 1, f"Expected broken duplicate images, got {unique_srcs}"
    save_screenshot(driver, "BUG-01_wrong_product_images.png")
    print(f"  [BUG CAPTURED] BUG-01: All {len(img_srcs)} products share src '{next(iter(unique_srcs))}'")

    # Reproduce BUG-04: Last Name field fails to accept input during Checkout
    wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    ).click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

    wait.until(EC.url_contains("/checkout-step-one.html"))
    first_name = wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
    last_name = driver.find_element(By.ID, "last-name")
    postal_code = driver.find_element(By.ID, "postal-code")

    first_name.send_keys("Sriyash")
    last_name.send_keys("Roy")
    postal_code.send_keys("560054")
    driver.find_element(By.ID, "continue").click()

    error_el = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    error_text = error_el.text.strip()
    assert "Last Name is required" in error_text, f"Expected Last Name error, got '{error_text}'"
    save_screenshot(driver, "BUG-04_checkout_lastname_bug.png")
    print(f"  [BUG CAPTURED] BUG-04: Checkout blocked with '{error_text}'")


def main() -> None:
    """Run all automated SauceDemo tests and save screenshots."""
    print("Starting SauceDemo Selenium Test Suite...")
    driver = create_driver(headless=True)
    try:
        test_valid_login(driver)
        test_invalid_login(driver)
        test_add_to_cart_and_checkout(driver)
        test_problem_user_bugs(driver)
        print("\nAll automated checks completed successfully!")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
