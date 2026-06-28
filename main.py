# #this library lets you send emails using python
# import smtplib
#
# #we name it connection because the smtp lets us connect to smtp (email) servers
# #we give the location of the email provider server. for gmail servers, the location is smtp.gmail.com
# #the part before @ is the identity of the email account and the part after @ is the identity of my email provider
# my_email = "..."
# password = "..."
# # connection = smtplib.SMTP("smtp.gmail.com")
# #or
# with smtplib.SMTP("smtp.mail.yahoo.com") as connection:
#     #tls = transport layer security. it secures our connection to the email server and prevents from interception
#     connection.starttls()
#
#     #logging in to email provider
#     connection.login(user= my_email, password= password)
#
#     #we should write subject for the mail we are sending so it won't be subjected for a spam
#     #adding two new lines to the text message so the body of the mail stands out of the subject
#     connection.sendmail(from_addr= my_email,
#                         to_addrs= "...",
#                         msg= "Subject:Hello\n\nthis is not a test message")
#     #just like with files, we close the connection at the end
# # connection.close()

import datetime as dt

#the second datetime is a class (not with capital C)
#the now object shows us today's date
now = dt.datetime.now()
dayofweek = now.weekday()
# print(dayofweek)

#creating a date object of our owm
date_of_birth = dt.datetime(year= 2000, month= 7, day= 2, hour= 4)
print(date_of_birth)