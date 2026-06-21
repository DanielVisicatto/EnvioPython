import time
import os
import pyautogui
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

USER_DATA_DIR = r"C:\WhatsAppProfile"


def iniciar_driver():
    options = webdriver.ChromeOptions()
    options.add_argument(f"user-data-dir={USER_DATA_DIR}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    driver.get("https://web.whatsapp.com")

    return driver


def aguardar_login(driver, timeout=10):

    seletores = [
        "div[data-testid='chat-list']",
        "div[id='side']",
        "div[contenteditable='true'][data-tab='3']",
        "header div[role='button']",
    ]

    for sel in seletores:

        try:

            WebDriverWait(driver, timeout).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, sel)
                )
            )

            print(f"[OK] WhatsApp Web carregado (seletor: {sel})")

            return True

        except Exception:

            continue

    print("[ERRO] Tela principal não carregou.")

    return False


def enviar_mensagem_contato(
    driver,
    numero,
    mensagem,
    arquivo=None
):

    url = f"https://web.whatsapp.com/send?phone={numero}"

    driver.get(url)

    try:

        try:

            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        "//button[contains(text(),'Enviar')]"
                    )
                )
            ).click()

            time.sleep(1)

        except Exception:

            pass

        WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "div[contenteditable='true'][data-tab='10']"
                )
            )
        )

        if arquivo:

            _enviar_arquivo(
                driver,
                arquivo,
                mensagem
            )

        else:

            campo = driver.find_element(
                By.CSS_SELECTOR,
                "div[contenteditable='true'][data-tab='10']"
            )

            campo.click()

            campo.send_keys(
                mensagem + Keys.ENTER
            )

        print(
            f"Mensagem enviada para {numero} às {datetime.now().strftime('%H:%M:%S')}"
        )

        time.sleep(2)

    except Exception as e:

        print(
            f"Falha ao enviar para {numero}: {e}"
        )


def enviar_mensagem_grupo(driver, nome_grupo, mensagem, arquivo=None):
    codigo = "FSnoPlBb14i0cIsaY9sZzU"
    url_grupo = f"https://web.whatsapp.com/accept?code={codigo}"
    driver.get(url_grupo)

    try:
        entrar_btn = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Entrar no grupo')]"))
        )
        entrar_btn.click()
        time.sleep(2)
    except:
        pass

    try:
        WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']"))
        )
    except Exception as e:
        print(f"Não foi possível abrir o grupo: {e}")
        return

    time.sleep(1)

    try:
        if arquivo:
            _enviar_arquivo(driver, arquivo, mensagem)
        else:
            campo = driver.find_element(By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']")
            campo.click()
            campo.send_keys(mensagem + Keys.ENTER)
        print(f"Mensagem enviada para o grupo '{nome_grupo}' às {datetime.now().strftime('%H:%M:%S')}")
        time.sleep(1)
    except Exception as e:
        print(f"Erro no grupo '{nome_grupo}': {e}")
        


def _enviar_arquivo(driver, caminho_arquivo, legenda=""):

    if not os.path.exists(caminho_arquivo):
        print(f"Arquivo não encontrado: {caminho_arquivo}")
        return

    # 1. Clica no botão +
    clip_selectors = [
        "span[data-testid='plus-rounded']",
        "span[data-icon='plus-rounded']",
        "span[data-icon='clip']",
        "div[title='Anexar']",
    ]

    clip = None

    for sel in clip_selectors:

        try:

            clip = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        sel
                    )
                )
            )

            if clip:
                break

        except Exception:
            continue

    if not clip:

        print("Botão '+' não encontrado.")

        return

    clip.click()

    time.sleep(1)

    # 2. Clica em Photos & videos
    try:

        photo_item = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//span[contains(text(),'Photos & videos')] | "
                    "//span[contains(text(),'Fotos e vídeos')] | "
                    "//span[contains(text(),'Fotos e videos')]"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            photo_item
        )

        time.sleep(1)

    except Exception:

        print("Menu Photos & videos não encontrado.")

    # 3. Procura TODOS os inputs
    inputs = driver.find_elements(
        By.XPATH,
        "//input[@type='file']"
    )

    print(f"Inputs encontrados: {len(inputs)}")

    for i, inp in enumerate(inputs):

        try:

            print("--------------------------------")

            print(f"INPUT {i}")

            print(
                "accept:",
                inp.get_attribute("accept")
            )

            print(
                "display:",
                inp.is_displayed()
            )

            print(
                "enabled:",
                inp.is_enabled()
            )

        except Exception:

            pass

    if not inputs:

        print("Nenhum input encontrado.")

        return

    file_input = inputs[-1]

    arquivo = os.path.abspath(caminho_arquivo)

    print("Arquivo:", arquivo)

    file_input.send_keys(arquivo)

    time.sleep(3)

    print("Confirmando seleção do arquivo (Enter)...")
    pyautogui.press('enter')
    time.sleep(1)
    driver.execute_script("window.focus();")
    time.sleep(2)

    print("Aguardando preview e botão de envio...")
    time.sleep(3)

    # 4. Aguarda botão enviar
    send_selectors = [

        "div[aria-label='Send 1 selected']",

        "span[data-icon='wds-ic-send-filled']",

        "div[role='button'][aria-label*='Send']",

        "div[role='button'][aria-label*='Enviar']",

        "span[data-icon='send']",
    ]

    send_btn = None

    for sel in send_selectors:

        try:

            send_btn = WebDriverWait(driver, 60).until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        sel
                    )
                )
            )

            if send_btn:
                break

        except Exception:

            continue

    if not send_btn:

        print("Botão de envio não apareceu.")

        return

    # 5. Legenda
    if legenda:

        try:

            leg_field = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        "div[contenteditable='true'][data-testid='caption-input']"
                    )
                )
            )

            leg_field.click()

            leg_field.send_keys(legenda)

        except Exception:

            pass

    # 6. Envia
    try:
        send_btn.click()
    except Exception:
        driver.execute_script("arguments[0].click();", send_btn)

    print("Arquivo enviado com sucesso.")

    time.sleep(1)
    print("Limpando janelas residuais...")
    pyautogui.hotkey('alt', 'f4')
    time.sleep(0.5)
    driver.execute_script("window.focus();")