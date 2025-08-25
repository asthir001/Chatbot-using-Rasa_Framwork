# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/core/actions/#custom-actions/


# This is a simple example for a custom action which utters "Hello World!"

from typing import Any, Text, Dict, List
import sqlite3
import nltk
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import smtplib
from smtplib import SMTPConnectError, SMTPException, SMTPAuthenticationError
import math, random

class UserSelectSchedule(Action):

    def name(self) -> Text:
        return "user_select_schedule"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        conn = sqlite3.connect('techvanza.db')
        user_message = str((tracker.latest_message)['text'])

        messages = []

        for event in (list(tracker.events))[:]:
            if event.get("event") == "user":
                messages.append(event.get("text"))
        msg = messages[-2]
        exe_str = ''
        user_message = messages[-1]
        print("Messages : ", messages)
        user_message = user_message.upper()
        print(user_message,msg)
        if 'SCHED' and 'QUIZZARD' in user_message:
            exe_str = "Select name, schedule from events where name = 'QUIZZARD'"
        elif 'SCHED' and "CODE RACE" in user_message:
            exe_str = "Select name, schedule from events where name = 'CODE RACE'"
        elif 'SCHED' and "WEBVERSE" in user_message:
            exe_str = "Select name, schedule from events where name = 'WEBVERSE'"
        elif 'SCHED' and "TRAPPED" in user_message:
            exe_str = "Select name, schedule from events where name = 'TRAPPED'"
        elif 'SCHED' and "TYPEWRITER" in user_message:
            exe_str = "Select name, schedule from events where name = 'TYPEWRITER'"
        elif 'SCHED' and "FUNWIN" in user_message:
            exe_str = "Select name, schedule from events where name = 'FUNWIN'"
        elif 'SCHED' and "PUBG" in user_message:
            exe_str = "Select name, schedule from events where name = 'PUBG'"
        elif 'SCHED' and "COUNTER STRIKE 1.6" in user_message:
            exe_str = "Select name, schedule from events where name = 'COUNTER STRIKE 1.6'"
        elif 'SCHED' and "NEED FOR SPEED" in user_message:
            exe_str = "Select name, schedule from events where name = 'NEED FOR SPEED'"
        elif 'SCHED' and "MOVIE POSTER" in user_message:
            exe_str = "Select name, schedule from events where name = 'MOVIE POSTER'"

        content = conn.execute(exe_str)
        content_text = ''
        for index, value in enumerate(content):
            content_text += str(value[0]) + "\n"+str(value[1])+"\n"

        content_text += "Schedule"
        dispatcher.utter_message(text=content_text)

        return []


class UserSelectEvent(Action):

    def name(self) -> Text:
        return "user_select_info"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        conn = sqlite3.connect('techvanza.db')
        user_message = str((tracker.latest_message)['text'])

        messages = []
        exe_str = ''
        for event in (list(tracker.events))[:1000]:
            if event.get("event") == "user":
                messages.append(event.get("text"))
        msg = messages[-2]
        user_message = messages[-1]
        print("Messages : ", messages)
        user_message = user_message.upper()
        print(user_message,msg)
        if 'INFO' and 'QUIZZARD' in user_message:
            exe_str = "Select name, description from events where name = 'QUIZZARD'"
        elif 'INFO' and "CODE RACE" in user_message:
            exe_str = "Select name, description from events where name = 'CODE RACE'"
        elif 'INFO' and "WEBVERSE" in user_message:
            exe_str = "Select name, description from events where name = 'WEBVERSE'"
        elif 'INFO' and "TRAPPED" in user_message:
            exe_str = "Select name, description from events where name = 'TRAPPED'"
        elif 'INFO' and "TYPEWRITER" in user_message:
            exe_str = "Select name, description from events where name = 'TYPEWRITER'"
        elif 'INFO' and "FUNWIN" in user_message:
            exe_str = "Select name, description from events where name = 'FUNWIN'"
        elif 'INFO' and "PUBG" in user_message:
            exe_str = "Select name, description from events where name = 'PUBG'"
        elif 'INFO' and "COUNTER STRIKE 1.6" in user_message:
            exe_str = "Select name, description from events where name = 'COUNTER STRIKE 1.6'"
        elif 'INFO' and "NEED FOR SPEED" in user_message:
            exe_str = "Select name, description from events where name = 'NEED FOR SPEED'"
        elif 'INFO' and "MOVIE POSTER" in user_message:
            exe_str = "Select name, description from events where name = 'MOVIE POSTER'"

        content = conn.execute(exe_str)
        content_text = ''
        for index, value in enumerate(content):
            content_text += str(value[0]) + "\n" + str(value[1]) + "\n"

        content_text += "(Description)"
        dispatcher.utter_message(text=content_text)

        return []

class Register(Action):

    def name(self) -> Text:
        return "registration"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        conn = sqlite3.connect('techvanza.db')
        user_message = str((tracker.latest_message)['text'])
        messages = []
        try:
            for event in (list(tracker.events))[:1000]:
                if event.get("event") == "user":
                    messages.append(event.get("text"))

            print("Messages : ", messages)
            Register.event = messages[-4]
            Register.event = nltk.word_tokenize(Register.event)
            Register.event = Register.event[-1]
            Register.name = messages[-2].upper()
            Register.email = messages[-1]
            print(Register.name, Register.event, Register.email)


            if Register.name or Register.email == None:

                digits = "0123456789"
                Register.OTP = ""
                for i in range(4):
                    Register.OTP += digits[math.floor(random.random() * 10)]
                print(Register.OTP)
                mail_msg = Register.name+",\n\nOTP for the For"+ Register.event + "\n\n"+Register.OTP+"\n\n Regards,"+"\nAsthir Kushwaha"
                print(messages)
                fromadd = 'asthir.kushwaha2001@gmail.com'
                toadd = Register.email
                username = 'asthir.kushwaha2001@gmail.com'
                obj = open('pass.txt')
                password = obj.read()
                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.ehlo()
                server.starttls()
                server.login(username, password)
                server.sendmail(fromadd, toadd, mail_msg)
                server.quit()

                content_text = Register.name+"\n"
                content_text += "OTP has been sent on your mail"
                dispatcher.utter_message(template="utter_otp")
                messages.clear()
            else:
                print("something went wrong")

        except SMTPAuthenticationError as x:
                print("Your email is wrong ", x)
        except SMTPConnectError as e:
            print("Your connection Error ", e)
        except SMTPException as a:
            print("error: ", a)


        return []

class Otp(Register):

    def name(self) -> Text:
        return "otp"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        conn = sqlite3.connect('techvanza.db')
        user_message = str((tracker.latest_message)['text'])

        messages = []

        for event in (list(tracker.events))[:]:
            if event.get("event") == "user":
                messages.append(event.get("text"))

        print("Messages : ", messages)
        otp = messages[-1]
        print("Messages : ", messages)
        print(otp)
        OTP = Register.OTP
        if (otp == OTP):
             conn.execute("insert into contact (name, email) values (?, ?)", (Register.name, Register.email))
             exe_str = "Select * from contact where name is '{0}'".format(Register.name)

             mail_msg = Register.name + ",\n\nYour registrations has been sucessfully done " + "\nFor the " + Register.event + "\n\n Regards," + "\nAsthir Kushwaha"
             print(messages)
             fromadd = 'asthir.kushwaha2001@gmail.com'
             toadd = Register.email
             username = 'asthir.kushwaha2001@gmail.com'
             obj = open('pass.txt')
             password = obj.read()
             server = smtplib.SMTP('smtp.gmail.com', 587)
             server.ehlo()
             server.starttls()
             server.login(username, password)
             server.sendmail(fromadd, toadd, mail_msg)
             server.quit()

             conn.execute(exe_str)
             content_text = Register.name + "\n"
             content_text += "Thank you for Registration ☺☺☺"+"\nCheck Your Mail For futher Details ☺☺ !!"
             dispatcher.utter_message(text=content_text)
             messages.clear()
        else:
            dispatcher.utter_message(template="utter_wrong_otp")


        return []




#

#mail_msg = name+",\n\nYour registrations has been sucessfully done "+"\nFor the "+ event +"\n\n Regards,"+"\nAsthir Kushwaha"
