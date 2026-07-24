"""
Configuração do servidor CoAP IoT Lab.

Altere HOST para o IP da máquina que executa o servidor (mesma LAN do Raspberry Pi).
Não altere a porta padrão do CoAP (5683).

Se HOST for None ou "", o servidor detecta automaticamente o IP da LAN.
"""

# Exemplo do enunciado: HOST = "192.168.1.63"
# Deixe None para auto-detectar o IP da interface de saída.
HOST = None
PORT = 5683

SERVER_NAME = "coap-iot-lab-node"
LOG_DIR = "logs"
LOG_FILE = "logs/server.log"

# Intervalo (segundos) para notificar observadores de CPU
CPU_OBSERVE_INTERVAL = 2.0
