import time

from selenium.common import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def select_person_to_sign(driver, person_email):
    wait = WebDriverWait(driver, 10)

    time.sleep(30)
    select_contact_bt = driver.find_element(By.XPATH, "//*[@id='selectContacts']")
    select_contact_bt.click()

    search_contact = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='text']")))
    search_contact.send_keys(Keys.CLEAR)
    search_contact.send_keys(person_email)

    time.sleep(3)
    tabela = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='contactsTable']")))
    elementos_tabela = tabela.find_elements(By.CSS_SELECTOR, "[data-testid*='CheckboxLabel']")
    elementos_tabela[0].find_element(By.CSS_SELECTOR, "[data-testid=contactName]").click()

    try:
        forward_bt = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
        forward_bt.click()
    except Exception as e:
        print(f"{person_email} não encontrado")
    
    assing_as = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-testid='signerSignAsSelectMenuActivator']")))
    assing_as.click()

    assign_option = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='selectFieldSignOption'][data-index='0']")))
    assing_opt_to_click = assign_option.find_element(By.CSS_SELECTOR, "[title='Assinar']")
    assing_opt_to_click.click()

    add_bt = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
    add_bt.click()

    time.sleep(3)

def select_person_parties(driver, person_email, search_name):
    wait = WebDriverWait(driver, 10)

    select_contact_bt = driver.find_element(By.CSS_SELECTOR, "[data-testid='addSignerFromContactsButton']")
    select_contact_bt.click()

    search_contact = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='text']")))
    search_contact.send_keys(Keys.CONTROL + "a")
    search_contact.send_keys(person_email)

    time.sleep(3)
    tabela = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='contactsTable']")))
    nomes = tabela.find_elements(By.CSS_SELECTOR, "[data-testid*='CheckboxLabel']")

    for i in range(len(nomes)):
        if search_name is None:
            nomes[0].click()
        else:
            if search_name in nomes[i].text:
                nomes[i].click()
                break


    try:
        forward_bt = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
        forward_bt.click()
    except Exception as e:
        print(f"{person_email} não encontrado")

    assing_as = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-testid='signerSignAsSelect']")))
    assing_as.click()

    party_option = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='selectFieldPartyOption'][data-index='1']")))
    party_opt_to_click = party_option.find_element(By.CSS_SELECTOR, f"[title='Parte']")
    party_opt_to_click.click()

    add_bt = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
    add_bt.click()

    time.sleep(3)


def select_person_witness(driver, person_email, search_name):
    wait = WebDriverWait(driver, 10)

    select_contact_bt = driver.find_element(By.XPATH, "//*[@id='selectContacts']")
    select_contact_bt.click()

    search_contact = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='text']")))
    search_contact.send_keys(Keys.CONTROL + "a")
    search_contact.send_keys(person_email)

    time.sleep(3)
    tabela = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='contactsTable']")))
    nomes = tabela.find_elements(By.CSS_SELECTOR, "[data-testid*='CheckboxLabel']")

    for i in range(len(nomes)):
        if search_name in nomes[i].text:
            nomes[i].click()
            break

    try:
        forward_bt = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
        forward_bt.click()
    except Exception as e:
        print(f"{person_email} não encontrado")

    assing_as = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-testid='signerSignAsSelect']")))
    assing_as.click()

    assign_option = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='selectFieldWitnessOption'][data-index='2']")))
    assing_opt_to_click = assign_option.find_element(By.CSS_SELECTOR, f"[title='Testemunha']")
    assing_opt_to_click.click()

    add_bt = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "button[data-testid='contactsNextStepButton']")))
    add_bt.click()

    time.sleep(3)


def define_message(driver, subject_text, message_text):
    wait = WebDriverWait(driver, 10)
    try:
        subject_field = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[data-testid='subjectInput']")))
        driver.execute_script("arguments[0].scrollIntoView(true);", subject_field)
        subject_field.clear()
        time.sleep(3)
        subject_field.send_keys(subject_text)

        message_field = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='documentMessageField']")))
        driver.execute_script("arguments[0].scrollIntoView(true);", message_field)
        time.sleep(3)
        message_field.send_keys(message_text)
    except TimeoutException:
        print("Campo de mensagem não encontrado!")

def settings(driver):
    wait = WebDriverWait(driver, 10)
    try:
        bt_settings = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[title*='Clique aqui para']")))
        aria_expanded = bt_settings.get_attribute("aria-expanded")
        if aria_expanded == "true":
            None
        elif aria_expanded is None or aria_expanded == "false":
            driver.execute_script("arguments[0].click();", bt_settings)
    except:
        None



    days_to_remember = driver.find_element(By.CSS_SELECTOR, "[data-testid='remindIntervalSelect']")
    days_to_remember.click()

    fourteen_days = driver.find_element(By.CSS_SELECTOR, "[title='A cada 14 dias']")
    fourteen_days.click()

def send_file_conclusion(driver):
    time.sleep(3)
    wait = WebDriverWait(driver, 10)
    send_bt = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='finishEnvelopeButton']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", send_bt)
    send_bt.click()

def send_another(driver):
    time.sleep(3)
    wait = WebDriverWait(driver, 10)

    send_another_bt = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='sendAnotherButton']")))
    send_another_bt.click()



