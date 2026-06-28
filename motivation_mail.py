import datetime as dt
import smtplib
import random

my_email = "..."
password = "..."

current_date = dt.datetime.now()
weekday = current_date.weekday()

with open("quotes.txt", "r") as file:
    #this makes the data read from the txt turn into a list of things in the txt file
    data = file.readlines()
    mail = random.choice(data)
    # print(mail)

if weekday == 0:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user= my_email, password= password)
        #to_addrs can be the same as from_addrs
        connection.sendmail(from_addr= my_email,
                            to_addrs= "danakarimi@rocketmail.com",
                            msg =f"Subject:Motivation\n\n{mail}")