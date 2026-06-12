from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def safe_click_by_testid(driver, data_testid_part, max_retries=3):
    """
    Finds and clicks an element, handling StaleElementReferenceException.
    """
    retries = 0
    while retries < max_retries:
        try:
            # Re-find the element inside the loop
            checkbox = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, f"[data-testid*='{data_testid_part}']"))
            )
            # Perform the click
            checkbox.click()
            print(f"Element with data-testid containing '{data_testid_part}' clicked successfully.")
            return
        except StaleElementReferenceException:
            print(f"StaleElementReferenceException caught. Retrying... ({retries + 1}/{max_retries})")
            retries += 1
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return
    print(f"Failed to click after {max_retries} retries due to StaleElementReferenceException.")

