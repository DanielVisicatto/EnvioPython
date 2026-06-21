import time
from apscheduler.schedulers.background import BackgroundScheduler
from whatsapp_sender import (
    iniciar_driver,
    aguardar_login,
    enviar_mensagem_contato,
    enviar_mensagem_grupo
)
from config_mensagens import MENSAGENS

scheduler = BackgroundScheduler()

def agendar_todas(driver):
    for item in MENSAGENS:
        if "grupo" in item:
            scheduler.add_job(
                enviar_mensagem_grupo,
                'date',
                run_date=item["quando"],
                args=[driver, item["grupo"], item["msg"], item.get("arquivo")],
                misfire_grace_time=60
            )
        elif "numero" in item:
            scheduler.add_job(
                enviar_mensagem_contato,
                'date',
                run_date=item["quando"],
                args=[driver, item["numero"], item["msg"], item.get("arquivo")],
                misfire_grace_time=60
            )

if __name__ == "__main__":
    print("Iniciando WhatsApp Web...")
    driver = iniciar_driver()
    if not aguardar_login(driver):
        print("Falha no login. Encerrando.")
        driver.quit()
        exit()

    agendar_todas(driver)
    scheduler.start()
    print("Aguardando horários programados...")
    try:
        while scheduler.get_jobs():
            time.sleep(1)
    except KeyboardInterrupt:
        scheduler.shutdown()
        driver.quit()