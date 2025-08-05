from machine import Pin, PWM
from pca9685 import PCA9685

class MotorController:
    def __init__(self, pin1, pin2, pwm_pin, frequency=1000):
        """
        Initialize motor with direction pins and PCA9685 PWM control

        Args:
            pin1, pin2: GPIO pins for direction control
            pwm_pin: Analog pin for PWM speed control
            frequency: PWM frequency in Hz (default 1000)
        """
        self.in1 = Pin(pin1, Pin.OUT)
        self.in2 = Pin(pin2, Pin.OUT)
        self.pwm = PWM(Pin(pwm_pin))
        self.speed = 0 # 0-4095 (12-bit resolution)

        # Set fixed frequency for this motor
        self.pwm.freq(frequency)

        # Initiallize motor to stop 
        self.stop()

    def set_speed(self, speed):
        """
        Set motor speed (0-1) 

        Args:
        speed: Speed percentage (0-1)
        """

        if speed < 0: 
            speed = 0 
        elif speed > 1:
            speed = 1
    
        # Convert speed percentage to 12-bit PWM value (0-4095)
        self.speed = int(speed * 65535)

        # Set PWM duty cycle for this motor
        self.pwm.duty_u16(self.speed)

    def stop(self):
        self.in1.value(0)
        self.in2.value(0)
        self.set_speed(0)

    def forward(self, speed=100):
        self.in1.value(1)
        self.in2.value(0)
        self.set_speed(speed)

    def reverse(self, speed=100):
        self.in1.value(0)
        self.in2.value(1)
        self.set_speed(speed)

    def get_speed(self):
        return int((self.speed / 65535) * 100)