-- Active: 1723487130147@@www.aals.ch@3306
import smtplib
import socket

def check_smtp_server(host, port=25, timeout=10):
       try:
           with smtplib.SMTP(host, port, timeout=timeout) as server:
               server.ehlo()
               return True
       except (socket.gaierror, socket.error, smtplib.SMTPException):
           return False

   # Beispielnutzung
mail_server = "mail.winikerimmo.ch"
is_active = check_smtp_server(mail_server)
print(f"Ist der Mailserver {mail_server} aktiv? {'Ja' if is_active else 'Nein'}")
   