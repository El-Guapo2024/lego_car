from motor import Motor
import sys 
import time
import select

# Motor delantero izquierdo
# D2 - Pin5 
# D3 - Pin6 
motor = Motor(5, 6)

print("Listo. Escribe 'w' (adelante), 's' (atras), 'x' (detener). Presiona Enter despues de cada comando.")


while True:
  if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
    cmd = sys.stdin.readline().strip().lower()

    if cmd == 'w':
      print("Adelante")
      motor.adelante()

    elif cmd == 's':
      print("Atras")
      motor.atras()

    elif cmd == "x":
      print("Detener")
      motor.alto()

    else: 
      print("No reconozco el comando:", cmd)

  time.sleep(0.1)
  