import time


def open_current_month_folder(driver, url_current_month_folder):
    time.sleep(3)
    driver.get(url_current_month_folder)

    time.sleep(10)