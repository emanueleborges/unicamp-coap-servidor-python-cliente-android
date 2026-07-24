# Prática 3 – CoAP IoT Lab

Entrega da **Prática 3 – Servidor CoAP em Python e cliente Android** (Unicamp / IoT).

| Pasta | Conteúdo |
|-------|----------|
| [`coap_iot_lab/`](./coap_iot_lab) | Servidor CoAP em Python (`aiocoap`) |
| [`coap_iot/`](./coap_iot) | App Android Kotlin (`Californium`) |
| [`Prtica3.pdf`](./Prtica3.pdf) | Enunciado |

## Arquitetura

```
Computador (Python + aiocoap)  ←── CoAP/UDP :5683 ──→  Raspberry Pi 5 (App Kotlin)
  /.well-known/core
  /system/*  /environment/*  /actuators/*
```

## 1) Servidor Python

```bash
cd coap_iot_lab
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Em app/config.py defina o IP da sua máquina, ex.:
#   HOST = "192.168.1.63"
# Se HOST = None, o IP da LAN é detectado automaticamente.
# Porta CoAP permanece 5683.

python run_server.py
```

Saída esperada:

```
... | INFO | server | Inicializando servidor CoAP 'coap-iot-lab-node'...
... | INFO | server | Servidor CoAP ativo em coap://<SEU_IP>:5683
```

### Recursos

| URI | Método | Descrição |
|-----|--------|-----------|
| `/.well-known/core` | GET | Descoberta (link-format) |
| `/system/cpu` | GET + Observe | CPU % |
| `/system/memory` | GET | Memória |
| `/system/disk` | GET | Disco |
| `/system/uptime` | GET | Uptime |
| `/system/time` | GET | Relógio |
| `/system/hostname` | GET | Hostname |
| `/environment/random-temperature` | GET | Temp. simulada |
| `/environment/random-humidity` | GET | Umidade simulada |
| `/environment/random-light` | GET | Luz simulada |
| `/actuators/message` | GET/POST | Exibe texto no terminal |
| `/actuators/log` | POST | Grava em `logs/actuator.log` |

## 2) App Android

Abra a pasta `coap_iot/` no Android Studio (Empty Views Activity equivalente já montada).

1. Sync Gradle  
2. Conecte o Raspberry (`adb devices`)  
3. Run no Pi 5  
4. No app: digite o **IP do computador** que roda o servidor  
5. **Descobrir Recursos** → toque em um path da lista  
6. **Observar CPU** / enviar mensagem / log  

Package: `com.example.coap_iot` · Min SDK 26 · Californium 3.14.0

### Parte D (implementada)

Botões extras no app invocam recursos que o enunciado lista como “não usados” pelo cliente básico:

- `/system/uptime`, `/system/time`, `/system/hostname`
- `/environment/random-humidity`, `/environment/random-light`

## 3) Documento teórico (Parte C)

Arquivo gerado:

[`Emanuel_Borges_Pratica3_CoAP_Documento.pdf`](./Emanuel_Borges_Pratica3_CoAP_Documento.pdf)

Para regenerar:

```bash
.venv-pdf/bin/python scripts/gerar_documento_coap_pratica3.py
```

O PDF (3–5 páginas) cobre introdução IoT/restrições, funcionamento do CoAP, Observe, comparação HTTP/MQTT, aiocoap/Californium e a aplicação desta prática.
# unicamp-coap-servidor-python-cliente-android
