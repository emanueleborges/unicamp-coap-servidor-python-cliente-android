#!/usr/bin/env python3
"""Gera o documento teórico + evidências da Parte C — Prática 3 (CoAP)."""

from pathlib import Path

from fpdf import FPDF

ROOT = Path(__file__).resolve().parents[1]
FONT = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
OUT = ROOT / "Emanuel_Borges_Pratica3_CoAP_Documento.pdf"
EVIDENCE = ROOT / "evidence_pratica3"


class Pdf(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Body", size=9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"Página {self.page_no()}/{{nb}}", align="C")


def reset_x(pdf: Pdf):
    pdf.set_x(pdf.l_margin)


def h1(pdf: Pdf, text: str):
    reset_x(pdf)
    pdf.set_font("Body", size=14)
    pdf.set_text_color(15, 118, 110)
    pdf.multi_cell(0, 7, text)
    pdf.ln(1.5)


def h2(pdf: Pdf, text: str):
    reset_x(pdf)
    pdf.set_font("Body", size=12)
    pdf.set_text_color(28, 25, 23)
    pdf.multi_cell(0, 6, text)
    pdf.ln(1)


def body(pdf: Pdf, text: str):
    reset_x(pdf)
    pdf.set_font("Body", size=10.5)
    pdf.set_text_color(40, 40, 40)
    pdf.multi_cell(0, 5.4, text)
    pdf.ln(1.5)


def bullet(pdf: Pdf, text: str):
    reset_x(pdf)
    pdf.set_font("Body", size=10.5)
    pdf.set_text_color(40, 40, 40)
    pdf.multi_cell(0, 5.4, f"• {text}")
    pdf.ln(0.6)


def caption(pdf: Pdf, text: str):
    reset_x(pdf)
    pdf.set_font("Body", size=9.5)
    pdf.set_text_color(70, 70, 70)
    pdf.multi_cell(0, 4.8, text)
    pdf.ln(2)


def add_image(pdf: Pdf, path: Path, caption_text: str, max_h: float = 95):
    if not path.exists():
        body(pdf, f"[Evidência ausente: {path.name}]")
        return
    pdf.add_page()
    h2(pdf, caption_text.split("—")[0].strip() if "—" in caption_text else caption_text)
    caption(pdf, caption_text)
    usable_w = pdf.w - pdf.l_margin - pdf.r_margin
    # limita altura para caber com legenda
    pdf.image(str(path), x=pdf.l_margin, w=usable_w, h=max_h)
    pdf.ln(2)
    reset_x(pdf)
    pdf.set_font("Body", size=8.5)
    pdf.set_text_color(110, 110, 110)
    pdf.multi_cell(0, 4.2, f"Arquivo: evidence_pratica3/{path.name}")


def main():
    pdf = Pdf()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_font("Body", "", FONT)
    pdf.add_page()
    pdf.set_margins(16, 16, 16)

    reset_x(pdf)
    pdf.set_font("Body", size=16)
    pdf.set_text_color(15, 118, 110)
    pdf.multi_cell(0, 8, "Prática 3 – Documento sobre o Protocolo CoAP")
    pdf.ln(1)
    reset_x(pdf)
    pdf.set_font("Body", size=11)
    pdf.set_text_color(60, 60, 60)
    for line in [
        "Aluno: Emanuel Borges",
        "Disciplina: IoT / Android Embarcado (Unicamp)",
        "Aplicação: servidor CoAP em Python (aiocoap) + cliente Android (Californium)",
        "Pastas: coap_iot_lab/ (servidor) e coap_iot/ (app Kotlin)",
        "Teste real: Raspberry Pi 5 (cliente) ↔ PC 192.168.1.8:5683 (servidor)",
    ]:
        reset_x(pdf)
        pdf.multi_cell(0, 5.5, line)
    pdf.ln(2)
    y = pdf.get_y()
    pdf.set_draw_color(15, 118, 110)
    pdf.line(16, y, 194, y)
    pdf.ln(4)

    h1(pdf, "1. Introdução: aplicação IoT e restrições")
    body(
        pdf,
        "A Prática 3 implementa um laboratório de monitoramento e atuação remota baseado em "
        "CoAP (Constrained Application Protocol). No computador do aluno, um servidor Python "
        "expõe recursos REST-like sobre UDP (porta 5683): métricas reais do sistema operacional "
        "(/system/cpu, /system/memory, /system/disk, uptime, time, hostname), sensores "
        "simulados de ambiente (/environment/random-temperature, humidity, light) e atuadores "
        "(/actuators/message e /actuators/log). No Raspberry Pi 5 com Android, um aplicativo "
        "Kotlin descobre esses recursos via /.well-known/core, consulta sensores com GET, "
        "observa a CPU com Observe e envia comandos com POST.",
    )
    body(
        pdf,
        "Em IoT, dispositivos frequentemente operam sob restrições severas: pouca memória RAM/flash, "
        "processadores de baixo clock, rádios com duty-cycle limitado, baterias e redes com perdas "
        "(Wi-Fi congestionado, 802.15.4, LPWAN). Nesses cenários, HTTP/TCP completo pode ser "
        "pesado (handshake, cabeçalhos verbose, conexões longas). O CoAP foi projetado exatamente "
        "para esse perfil: mensagens curtas, modelo request/response semelhante ao REST, "
        "transporte UDP e mecanismos opcionais de confirmação (CON/ACK) e observação assíncrona.",
    )
    bullet(
        pdf,
        "Restrição de energia: menos bytes e menos round-trips reduzem tempo de rádio ligado.",
    )
    bullet(
        pdf,
        "Restrição de banda/perda: CoAP tolera redes não confiáveis; retransmissão é local ao "
        "protocolo (mensagens confirmáveis), sem a sobrecarga de um stack TCP completo.",
    )
    bullet(
        pdf,
        "Restrição de processamento: parsing de cabeçalhos binários compactos é mais barato que "
        "HTTP textual.",
    )

    h1(pdf, "2. O que é CoAP e como funciona")
    body(
        pdf,
        "O CoAP é padronizado pela IETF (RFC 7252) como protocolo de aplicação para nós "
        "“constrained”. Conceitualmente, ele espelha o modelo Web: recursos identificados por URI "
        "(coap://host:5683/path), métodos GET, POST, PUT e DELETE, e códigos de resposta "
        "numéricos (ex.: 2.05 Content, 2.04 Changed, 4.00 Bad Request). A diferença central é o "
        "transporte: CoAP roda tipicamente sobre UDP (e pode usar DTLS para segurança), "
        "enquanto HTTP clássico usa TCP/TLS.",
    )
    h2(pdf, "2.1 Mensagens e confiabilidade")
    body(
        pdf,
        "Há quatro tipos de mensagem: Confirmable (CON), Non-confirmable (NON), "
        "Acknowledgement (ACK) e Reset (RST). Uma requisição CON exige ACK; se o ACK não "
        "chegar, o cliente retransmite com backoff. Isso oferece “confiabilidade leve” sem "
        "estabelecer sessão TCP. Tokens e Message IDs correlacionam requisições e respostas, "
        "inclusive quando a resposta é enviada em uma mensagem separada (separate response).",
    )
    h2(pdf, "2.2 Descoberta de recursos")
    body(
        pdf,
        "O recurso /.well-known/core (RFC 6690 — CoRE Link Format) lista os paths disponíveis "
        "com atributos como rt (resource type), title, ct (content-format) e obs (observável). "
        "No laboratório, o Android chama esse endpoint para popular a lista de recursos sem "
        "hardcode de todas as URIs — padrão importante em redes IoT dinâmicas.",
    )
    h2(pdf, "2.3 Observe (RFC 7641)")
    body(
        pdf,
        "Observe estende o GET: o cliente registra interesse em um recurso e o servidor envia "
        "notificações assíncronas quando o estado muda (ou periodicamente). É o equivalente "
        "prático a um “subscribe” leve, sem o broker intermediário típico do MQTT. Na prática, "
        "o recurso /system/cpu é observável: o app inicia Observe e recebe atualizações de "
        "utilização de CPU enquanto a relação permanece ativa.",
    )

    pdf.add_page()
    h1(pdf, "3. Comparação com HTTP e MQTT")
    body(
        pdf,
        "HTTP é ubíquo e excelente para a Web e APIs em servidores potentes, mas o overhead de "
        "TCP + cabeçalhos textuais pesa em sensores. MQTT é publish/subscribe eficiente e "
        "muito usado em telemetria, porém depende de um broker central e de um modelo "
        "diferente do REST. CoAP combina a familiaridade REST (CRUD sobre recursos) com "
        "transporte leve e Observe para push. Em uma sala de laboratório com Wi-Fi estável, "
        "CoAP sobre UDP entre PC e Raspberry é adequado e didático: o aluno vê URI, GET/POST "
        "e descoberta de forma análoga a uma API REST, mas no domínio IoT.",
    )
    bullet(pdf, "HTTP: conexão orientada a stream, headers longos, ideal para nuvem/browsers.")
    bullet(pdf, "MQTT: topics + QoS + broker; ótimo para muitos publishers; menos “REST”.")
    bullet(
        pdf,
        "CoAP: UDP, headers binários, /.well-known/core, Observe; encaixa em microcontroladores "
        "e gateways locais.",
    )

    h1(pdf, "4. Bibliotecas utilizadas nesta prática")
    h2(pdf, "4.1 aiocoap (servidor Python)")
    body(
        pdf,
        "O servidor usa a biblioteca aiocoap (assíncrona, baseada em asyncio). Recursos são "
        "classes que implementam render_get / render_post; ObservableResource permite "
        "updated_state() para notificar observadores. A documentação oficial e o repositório "
        "do projeto descrevem binding UDP, content-formats (JSON = 50, link-format = 40) e "
        "padrões de site/resource tree. Escolhemos JSON nas leituras de sensores por "
        "legibilidade no app Android e link-format na descoberta, conforme a RFC.",
    )
    h2(pdf, "4.2 Eclipse Californium (cliente Android)")
    body(
        pdf,
        "No app Kotlin, a dependência org.eclipse.californium:californium-core (3.14.0) oferece "
        "CoapClient para GET/POST e CoapObserveRelation para Observe. Californium é uma "
        "implementação madura em Java, adequada a Android (com exclusão de META-INF/legal/** "
        "no packaging por questões de licenças embutidas). Alternativas de cliente incluem "
        "nCoAP, Californium em backends JVM, ou clientes em C (libcoap) em firmwares.",
    )

    h1(pdf, "5. Outras formas de implementar servidor e cliente")
    bullet(
        pdf,
        "Servidor: libcoap (C), Californium Java, Go (go-coap), Node.js (node-coap), ou "
        "frameworks em RIOT/Zephyr para MCU.",
    )
    bullet(
        pdf,
        "Cliente: libcoap CLI (coap-client), copper (extensão browser histórica), apps nativos "
        "ou gateways HTTP↔CoAP (proxies) para integrar com APIs REST tradicionais.",
    )
    bullet(
        pdf,
        "Segurança: CoAPs (CoAP over DTLS, RFC 7252 / 8323 em alguns cenários) e OSCORE "
        "para proteção ponta a ponta em redes intermediadas.",
    )
    body(
        pdf,
        "No escopo da disciplina, Python + aiocoap no PC e Californium no Android cobrem bem "
        "os objetivos: descoberta, leitura, observação e atuação, com código legível e "
        "depuração simples (logs no terminal e painel do app).",
    )

    pdf.add_page()
    h1(pdf, "6. Integração da aplicação desenvolvida")
    body(
        pdf,
        "Arquitetura: o PC publica o site CoAP; o Raspberry, na mesma LAN Wi-Fi, aponta o IP "
        "no campo “Servidor CoAP” e executa: (1) GET /.well-known/core; (2) GET em paths "
        "listados; (3) Observe em /system/cpu; (4) POST texto em /actuators/message (aparece "
        "no terminal do servidor) e /actuators/log (grava logs/actuator.log). A Parte D "
        "estende o cliente para uptime, time, hostname, humidity e light — funções já "
        "existentes no servidor e antes subutilizadas.",
    )
    body(
        pdf,
        "Cuidados práticos: firewall do PC deve liberar UDP 5683; cliente e servidor devem "
        "estar na mesma sub-rede; o bind do aiocoap exige IP concreto (não 0.0.0.0) — por "
        "isso o servidor detecta o IP da LAN ou usa HOST em config.py, como pede o enunciado.",
    )

    h1(pdf, "7. Conclusão")
    body(
        pdf,
        "O CoAP demonstra que o modelo de recursos da Web pode ser adaptado a ambientes "
        "restritos sem abrir mão de descoberta, semântica REST e atualização assíncrona. "
        "Para a aplicação desta prática — monitoramento do host e atuação remota a partir "
        "de um dispositivo embarcado Android — o protocolo é adequado: baixo overhead, "
        "fácil mapeamento URI→função e suporte maduro em Python e Java/Kotlin. Em "
        "produções reais, acrescentam-se DTLS/OSCORE, autenticação e planejamento de "
        "retransmissões; no laboratório, o foco permanece na compreensão do fluxo CoAP e "
        "na integração cliente–servidor.",
    )
    body(
        pdf,
        "Referências consultadas / recomendadas: IETF RFC 7252 (CoAP), RFC 6690 (CoRE Link "
        "Format), RFC 7641 (Observe); documentação aiocoap; Eclipse Californium; material "
        "de aula e enunciado Prática 3 (Unicamp).",
    )

    # -------- Evidências experimentais --------
    pdf.add_page()
    h1(pdf, "8. Evidências do teste experimental (Raspberry Pi 5)")
    body(
        pdf,
        "As capturas abaixo foram obtidas em 24/07/2026, com o servidor Python em execução "
        "no host 192.168.1.8:5683 e o cliente CoAP IoT instalado no Raspberry Pi 5 "
        "(Android AOSP, 1280×720). Foram exercitados: descoberta /.well-known/core, "
        "Observe de /system/cpu, GETs da Parte D e POSTs nos atuadores.",
    )
    bullet(pdf, "Servidor: coap_iot_lab (aiocoap) — coap://192.168.1.8:5683")
    bullet(pdf, "Cliente: app Kotlin com.example.coap_iot no Raspberry Pi 5")
    bullet(pdf, "Resultado da descoberta: 11 recursos listados")
    bullet(pdf, "Observe CPU: notificações sucessivas com código CoAP 2.05")
    bullet(pdf, "Atuadores: POST /actuators/message e /actuators/log confirmados nos logs")

    h2(pdf, "8.1 Recursos descobertos (resumo)")
    for path in [
        "/actuators/log",
        "/actuators/message",
        "/environment/random-humidity",
        "/environment/random-light",
        "/environment/random-temperature",
        "/system/cpu",
        "/system/disk",
        "/system/hostname",
        "/system/memory",
        "/system/time",
        "/system/uptime",
    ]:
        bullet(pdf, path)

    h2(pdf, "8.2 Trechos dos logs do servidor")
    body(
        pdf,
        "Mensagens registradas em coap_iot_lab/logs/server.log e actuator.log durante o teste:",
    )
    log_lines = [
        "Servidor CoAP ativo em coap://192.168.1.8:5683",
        "actuators.message | Mensagem exibida na tela: Ola+Pratica3+CoAP",
        "actuators.log | Log registrado: Ola+Pratica3+CoAP",
        "actuator.log: 2026-07-24T15:56:10 | ACTUATOR | Ola+Pratica3+CoAP",
    ]
    for line in log_lines:
        reset_x(pdf)
        pdf.set_font("Body", size=9.5)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 5, f"  {line}")
    pdf.ln(2)

    # imagens
    shots = [
        (
            EVIDENCE / "02_ip_configurado.png",
            "Figura 1 — IP do servidor configurado no cliente (192.168.1.8) e UI do app CoAP IoT.",
            88,
        ),
        (
            EVIDENCE / "03_descoberta_recursos.png",
            "Figura 2 — Descoberta de recursos via /.well-known/core: lista parcial "
            "(/actuators/*, /environment/*) após GET bem-sucedido.",
            88,
        ),
        (
            EVIDENCE / "04_observe_cpu.png",
            "Figura 3 — Observe em /system/cpu: várias notificações OBS [2.05] com JSON "
            "(percent, count_logical, timestamp) e lista dos 11 recursos.",
            92,
        ),
        (
            EVIDENCE / "05_gets_parte_d.png",
            "Figura 4 — GET /system/uptime [2.05] (Parte D) junto com o fluxo de Observe CPU.",
            92,
        ),
        (
            EVIDENCE / "07b_backup_post_umidade.png",
            "Figura 5 — POST /actuators/message [2.04] e GET /environment/random-humidity [2.05] "
            "(Parte D — umidade).",
            88,
        ),
        (
            EVIDENCE / "06_texto_atuador.png",
            "Figura 6 — Campo do atuador e botões “Enviar mensagem (tela)” / “Registrar em log”.",
            88,
        ),
        (
            EVIDENCE / "09_server_logs.png",
            "Figura 7 — Evidência no servidor: bind em 192.168.1.8:5683 e registros dos "
            "POSTs nos atuadores (message + log).",
            100,
        ),
    ]

    for path, cap, max_h in shots:
        add_image(pdf, path, cap, max_h=max_h)

    pdf.output(str(OUT))
    print(f"Gerado: {OUT}")


if __name__ == "__main__":
    main()
