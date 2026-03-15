"""
Níveis de Log no Python (do menos para o mais grave):

- DEBUG: Informação detalhada. Use só quando estiver caçando bugs.
- INFO: Confirmação de que as coisas estão funcionando (ex: "usuário logou").
- WARNING: Aviso! Algo inesperado aconteceu, mas o programa não quebrou.
- ERROR: Deu ruim em alguma função, mas o sistema como um todo ainda está rodando.
- CRITICAL: Erro fatal. O banco de dados caiu ou o sistema inteiro travou.
"""

import logging

def configurar_log():
    logger = logging.getLogger("MeuSistemaLog")
    logger.setLevel(logging.DEBUG)

    file_handler = logging.FileHandler("meu_app.log", mode="a", encoding="utf-8")
    formato = logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s")

    file_handler.setFormatter(formato)

    logger.addHandler(file_handler)

    return logger

meu_log = configurar_log()

meu_log.info("Sistema de gerenciamento iniciado")

try:
    resultado = 10 / 0
except ZeroDivisionError:
    meu_log.error("Tentativa de divisão por zero detectada!")