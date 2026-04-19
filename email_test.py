import pandas as pd
import requests
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import datetime
from io import StringIO
now = datetime.datetime.now()

url = "https://en.wikipedia.org/wiki/List_of_Friends_episodes"
headers = {'User-Agent': 'Mozilla/5.0'}
response = requests.get(url, headers = headers)
html_data = StringIO(response.text)
tables=pd.read_html(html_data)
writer = pd.ExcelWriter('friends_allepisodes.xlsx', engine='openpyxl')
for i in range(1,11):
    season = tables[i]
    sheet_name = f"Season {i}"
    season.to_excel(writer, sheet_name = sheet_name, index = False)

writer.close()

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

filename = "friends_allepisodes.xlsx"

with open(filename, "rb") as attachment:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(attachment.read())

encoders.encode_base64(part)

part.add_header(
    "Content-Disposition",
    f"attachment; filename={filename}",
)

msg.attach(part)

msg['Subject'] = 'Friends episodes details[automated mail]' + '' + str(now.day) + '-' + str(now.month) + '-' + str(now.year)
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