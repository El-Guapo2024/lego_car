Instructions to setup Arduino:
Install: 
CH9102 driver
https://cdn-learn.adafruit.com/downloads/pdf/how-to-install-drivers-for-wch-usb-to-serial-chips-ch9102f-ch9102.pdf

First get micro python from:
https://micropython.org/download/?port=esp32

I got the master tar.xz


Use ESPTOOL.py
https://docs.espressif.com/projects/esptool/en/latest/esp32/used to install micro python

Pip install esptool

esptool.py erase_flash


# This command with lower  baud rate worked
esptool.py --chip esp32s3 --baud 115200 --before no_reset --after no_reset erase_flash







If doesn’t work look for port 
Run
ls /dev/tty.*

Connect ESP 32 on the right usb-C : 

Run again: 
ls /dev/tty.*

On Mac should be named: 
/dev/tty.usbmodem54CE0354801 # Something like this

Run this command to read information of port: 
esptool.py -p PORT flash-id



Learn things:
The little portable oscilloscope 
GenAi Teachable machine 


L293D Chip

https://lab-micropython.arduino.cc/ this is the website for micropython

Installing micro python:
https://docs.arduino.cc/micropython/first-steps/install-guide/

Code using Jupyter Notebook:
https://github.com/goatchurchprime/jupyter_micropython_developer_notebooks3D Printed mecanumhttps://howtomechatronics.com/projects/arduino-mecanum-wheels-robot/
Easy EDA

ESP 32 Arduino Datasheet: 
https://docs.arduino.cc/resources/datasheets/ABX00083-datasheet.pdfOscilloscope Reddit Info: 
https://www.reddit.com/r/AskElectronics/comments/gorxi1/are_diy_osciloscopes_worth_it/


First Do Car:
Then Dog:
Then
https://docs.open-quantum.org/

