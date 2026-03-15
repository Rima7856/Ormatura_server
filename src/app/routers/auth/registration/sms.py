from smsc_api import *


smsc = SMSC()
r = smsc.send_sms("79037547274", "Ваш пароль: 123", sender="sms")
r = smsc.send_sms("79999999999", "http://smsc.ru\nSMSC.RU", query="maxsms=3")
r = smsc.send_sms("79999999999", "0605040B8423F0DC0601AE02056A0045C60C036D79736974652E72750001036D7973697465000101", format=5)
