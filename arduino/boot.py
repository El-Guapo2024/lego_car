# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
import controlador_simple_de_motor
exec(open('controlador_simple_de_motor.py').read())
