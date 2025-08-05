from machine import Pin
from pca9685 import PCA9685

class PCA9685Singleton:
  _instance = None 

  def __new__(cls, i2c=None):
    if cls._instance is None:
      if i2c is None:
        raise ValueError("I2C instance required for first initialization")
      cls._instance = PCA9685(i2c)
    return cls._instance
  
  @classmethod
  def get_instance(cls, i2c=None):
    if cls._instance is None:
      raise RuntimeError("PCA96985 not initialized. Call PCA9685Singleton() first")
    return cls._instance
  
class Motor:
  def __init__(self, pin1, pin2, pwm_channel, frequency=1000):
    """
    Initialize motor with direction pins and PCA9685 PWM control

    Args:
      pin1, pin2: GPIO pins for direction control
      pca9685: PCA9685 driver instance 
      pwm_channel: PWM channel number (0-15)
      frequency: PWM frequency in Hz (default 1000)
    """
    self.in1 = Pin(pin1, Pin.OUT)
    self.in2 = Pin(pin2, Pin.OUT)
    self.pca9685 = PCA9685Singleton.get_instance()
    self.pwm_channel = pwm_channel
    self.speed = 0 # 0-4095 (12-bit resolution)

    # Set fixed frequency for this motor
    self.pca9685.set_pwm_freq(frequency)

    # Initiallize motor to stop 
    self.stop()

  def set_speed(self, speed):
    """
    Set motoor speed (0-100)

    Args:
      speed: Speed percentage (0-100)
    """

    if speed < 0: 
      speed = 0 
    elif speed > 100:
      speed = 100 
    
    # Convert speed percentage to 12-bit PWM value (0-4095)
    self.speed = int((speed/100)*4095)

    # Set PWM duty cycle for this motor
    self.pca9685.duty(self.pwm_channel, self.speed)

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
    return int((self.speed/4095)*100)