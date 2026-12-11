from playwright.sync_api import sync_playwright
# Your XPath from Inspect
XPATH = "/html/body/div[2]/main/div[1]/div[1]/div/div[1]/div/div/div/a"
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False, args=[
            "--start-maximized",
            "--window-size=1920,1080",
            "--disable-blink-features=AutomationControlled"
        ]) # Change to True for headless test
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")

    try:
            # Wait for YOUR xpath element
        page.wait_for_selector(f"xpath={XPATH}", timeout=20000)
        score = page.locator(f"xpath={XPATH}").inner_text()
        print(score)
    except Exception:
        print("No live match found")

    page.screenshot(path="C:\\GENAI COURSE\\Day3_Assignment\\score.png")
    browser.close()