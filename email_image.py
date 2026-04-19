import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import datetime
import os

now = datetime.datetime.now()

print('composing the mail...')

#Update the mail details

SERVER= 'smtp.gmail.com'
PORT = 587
FROM = ''
TO = ''
PASS = ''

#print("FROM", FROM)
#print("PASS", PASS)
msg = MIMEMultipart()

body = "Hi,\n\nPlease find the attached image file.\n\nRegards"
msg.attach(MIMEText(body, "plain"))

filename1 = "image.png"

with open(filename1, "rb") as attachment:
    part1 = MIMEBase("application", "png")
    part1.set_payload(attachment.read())

encoders.encode_base64(part1)

part1.add_header(
    "Content-Disposition",
    f"attachment; filename={filename1.split('/')[-1]}"
)

filename2 = "image1.png"

with open(filename2, "rb") as attachment:
    part = MIMEBase("application", "png")
    part.set_payload(attachment.read())

encoders.encode_base64(part)

part.add_header(
    "Content-Disposition",
    f"attachment; filename={filename2.split('/')[-1]}"
)
msg.attach(part)
msg.attach(part1)

msg['Subject'] = 'Required new image [automated mail]' + '' + str(now.day) + '-' + str(now.month) + '-' + str(now.year)
msg['From'] = FROM
msg['To'] = TO

print('Initiating the server...')
server = smtplib.SMTP(SERVER, PORT)
server.set_debuglevel(1)
server.ehlo()
server.starttls()
server.ehlo()
server.login(FROM, PASS)
server.sendmail(FROM, TO, msg.as_string())
print('Email sent!')

server.quit()
