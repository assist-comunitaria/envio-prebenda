import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def make_login(driver, email, password):
    wait = WebDriverWait(driver, 30)

    email_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']")))
    email_field.send_keys(email)

    psw_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']")))
    psw_field.send_keys(password)

    login_bt =wait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='login_email_form']/button")))
    login_bt.click()

    if wait.until(EC.presence_of_element_located((By.CLASS_NAME, "recaptcha-checkbox-border"))):
        wait.until(EC.presence_of_element_located((By.XPATH, "// *[ @ id = '63052']")))

def select_profile(driver):
    wait = WebDriverWait(driver, 10)

    time.sleep(30)

    icon_profile = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='accountLink']")))
    icon_profile.click()

def add_file_to_sign(driver):
    wait = WebDriverWait(driver, 10)

    bt_add_files = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='documentUploadModalButton']")))
    bt_add_files.click()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-icon='file-check']")))
