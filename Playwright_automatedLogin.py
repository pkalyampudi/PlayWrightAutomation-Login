from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Set headless=True for background execution
        page = browser.new_page()

        # Navigate to IRCTC login page
        page.goto("https://www.irctc.co.in/nget/train-search")

        # Fill in login credentials
        page.fill("input[name='login']", "pkalyampudi@gmail.com")
        page.fill("input[name='password']", "tryagain@123")

        # Click the login button
        page.click("input[name='commit']")

        # Wait for navigation after login
        page.wait_for_load_state("networkidle")

        # Take a screenshot after login
        page.screenshot(path="logged_in.png")

        browser.close()

if __name__ == "__main__":
    run()
