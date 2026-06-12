import undetected_chromedriver as uc

from termo_filiacao.dict import dict_files
from login import *
from termo_filiacao.config import *
from find_current_folder import open_current_month_folder
from send_file import *


def all_automation():
    driver = uc.Chrome(version_main=148)

    driver.get(URL_LOGIN)

    try:
       # Login manual no momento que começar a rodar o script
       select_profile(driver)
       # Criar pasta manualmente antes da execução do script - mudar id na pasta config.py, na variável URL_CURRENT_MONTH_FOLDER
       open_current_month_folder(driver, URL_FOLDER_TERMO)

    except Exception as e:
        return f"Login unsuccessful. Error: {e}"

    cont = 0
    for person_email, file_way in dict_files.items():
        try:
            try:
                add_file_to_sign(driver, file_way)
            except Exception as e:
                print(f"Arquivo {file_way} não encontrado. Exception: {e}")
                open_current_month_folder(driver, URL_FOLDER_TERMO)
                cont += 1
                continue

            try:
                select_person_parties(driver, person_email, None)
                select_person_parties(driver, "economatogeral@comshalom.org", "ADAUTO JOSÉ DE OLIVEIRA JUNIOR")
                select_person_parties(driver, "assistgeral@comshalom.org", "Saulo Maia Dantas")
                select_person_witness(driver, "juridico3@comshalom.org", "Evelyn Barros Camboim")
                select_person_witness(driver, "juridico4@comshalom.org", "Manuelly Costa dos Santos")
            except Exception as e:
                print(f"Prebenda de {person_email} não enviada. Exception {e}")
                open_current_month_folder(driver, URL_FOLDER_TERMO)
                cont += 1
                continue

            define_message(driver, SUBJECT_TEXT, MESSAGE_TEXT)

            if cont == 0:
                settings(driver)

            send_file_conclusion(driver)

            print(f"Prebenda de {person_email} enviada")
            if cont < (len(dict_files)-1):
                open_current_month_folder(driver, URL_FOLDER_TERMO)
            cont+=1
        except Exception as e:
            cont += 1
            print(f"Prebenda de {person_email} não enviada")

if __name__ == "__main__":
    all_automation()


