import tkinter as tk
from datetime import datetime
from pathlib import Path
from email.message import EmailMessage
import smtplib
import os

LOG = Path("teclas.txt")
total_teclas = 0
inicio = datetime.now()

def registrar_tecla(event):
    global total_teclas

    total_teclas += 1

    horario = datetime.now().strftime("%H:%M:%S")
    tecla = event.keysym

    with LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{horario}] {tecla}\n")

    contador.config(text=f"Eventos registrados: {total_teclas}")

def enviar_relatorio():
    # Envia somente metadados da sessão,
    # nunca o conteúdo das teclas capturadas.
    remetente = os.getenv("EMAIL_REMETENTE")
    destinatario = os.getenv("EMAIL_DESTINATARIO")
    senha = os.getenv("EMAIL_SENHA")

    if not all([remetente, destinatario, senha]):
        print("[!] Configuração de e-mail ausente.")
        return

    mensagem = EmailMessage()
    mensagem["Subject"] = "Relatorio do laboratorio"
    mensagem["From"] = remetente
    mensagem["To"] = destinatario

    mensagem.set_content(
        f"Inicio: {inicio}\n"
        f"Fim: {datetime.now()}\n"
        f"Eventos registrados: {total_teclas}\n"
        "Nenhuma tecla foi enviada."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
        servidor.login(remetente, senha)
        servidor.send_message(mensagem)

    print("[+] Relatorio enviado.")

def finalizar():
    janela.destroy()

janela = tk.Tk()
janela.title("Keylogger Educacional")
janela.geometry("450x250")

tk.Label(
    janela,
    text="Laboratorio de captura de teclado",
    font=("Arial", 14)
).pack(pady=10)

tk.Label(
    janela,
    text="A captura ocorre somente nesta janela."
).pack()

entrada = tk.Entry(janela, width=45)
entrada.pack(pady=15)

entrada.bind("<Key>", registrar_tecla)

contador = tk.Label(
    janela,
    text="Eventos registrados: 0"
)
contador.pack(pady=5)

tk.Button(
    janela,
    text="Encerrar sessão",
    command=lambda: (enviar_relatorio(), finalizar())
).pack(pady=15)

janela.protocol("WM_DELETE_WINDOW", finalizar)

janela.mainloop()
