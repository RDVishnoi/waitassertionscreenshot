from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    # Launch browser
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Open login page
    page.goto("https://the-internet.herokuapp.com/login")

    # WAIT for username field
    page.wait_for_selector("#username")

    # Fill login details
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator("button[type='submit']").click()

    # ASSERTION - verify login success
    success_message = page.locator("div.flash.success")
    expect(success_message).to_be_visible()
    expect(success_message).to_contain_text("You logged into a secure area")

    # TAKE SCREENSHOT
    page.screenshot(path="login_success.png", full_page=True)

    # Pause to see result
    page.wait_for_timeout(3000)

    browser.close()

