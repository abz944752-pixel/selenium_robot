# screenshot_visible.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
import time
import pathlib
import sys
import traceback
import os

def take_visible_screenshot(url: str, filename: str = "dashboard.png", wait_seconds_after_load: int = 2):
    try:
        options = Options()
        

        options.add_argument("--start-maximized")
        

       
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

        print("Opening:", url)
        driver.get(url)

        # Wait until document.readyState == 'complete' (page fully loaded)
        WebDriverWait(driver, 20).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        print("Page loaded.")

        # Extra short wait to allow animations or lazy-loaded widgets to appear
        if wait_seconds_after_load and wait_seconds_after_load > 0:
            print(f"Waiting an extra {wait_seconds_after_load} second(s) for UI to settle...")
            time.sleep(wait_seconds_after_load)

        downloads = pathlib.Path.home() / "Downloads"
        downloads.mkdir(parents=True, exist_ok=True)
        out_path = downloads / filename

        saved = driver.save_screenshot(str(out_path))
        if saved:
            print(f" Screenshot saved at: {out_path}")
        else:
            print(" Screenshot not saved (save_screenshot returned False)")

        #time koi bhi kar sakty ka kitna time hamny is ko visible karana 
        print("Browser will close in 2 seconds...")
        time.sleep(10)
        driver.quit()

    except Exception as e:
        print("Error occurred:")
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        sys.exit(1)

if __name__ == "__main__":
    # --- Customize yahan agar chaho ---
    target_url = "https://blizon.tech/"      
    out_filename = "example.png"          
    extra_wait = 2                       
    # -----------------------------------

    take_visible_screenshot(target_url, out_filename, extra_wait)
