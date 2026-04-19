#http requests
import requests

from bs4 import BeautifulSoup #web scrapping
#send the mail
import smtplib

#mail body
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#system date and time manipulation
import datetime


now = datetime.datetime.now()

#email content placeholder

content = ''

#extracting the news

def extract_news(url):
    print('Extracting the news:')
    cnt = ''
    cnt +=('<b>HN Top stories:</b>\n'+'<br>'+'-'*50+'<br>')
    response = requests.get(url)
    content = response.content
    soup = BeautifulSoup(content, 'html.parser')
    for i, tag in enumerate(soup.select('.titleline a')):
        cnt += f"{i+1} :: {tag.text}<br>"
    return(cnt)

cnt = extract_news('https://news.ycombinator.com/')
content += cnt
content += ('<br>--------------<br>')
content += ('<br><br>End of Message')

#Let's send the mail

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

msg['Subject'] = 'Top news stories HN[automated mail]' + '' + str(now.day) + '-' + str(now.month) + '-' + str(now.year)
msg['From'] = FROM
msg['To'] = TO

msg.attach(MIMEText(content, 'html'))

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





