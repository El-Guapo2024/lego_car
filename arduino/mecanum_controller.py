import math
from machine import Pin, PWM
from motor_controller import MotorController

class MecanumController:
    def __init__(self, front_left_pins, front_right_pins, back_left_pins, back_right_pins, frequency=1000):
        """
        Initialize Mecanum controller with pin tuples for each motor.

        Args:
            front_left_pins: (pin1, pin2, pwm_pin) for front left motor
            front_right_pins: (pin1, pin2, pwm_pin) for front right motor
            back_left_pins: (pin1, pin2, pwm_pin) for back left motor
            back_right_pins: (pin1, pin2, pwm_pin) for back right motor
        """
        self.front_left_motor = MotorController(*front_left_pins, frequency)
        self.front_right_motor = MotorController(*front_right_pins, frequency)
        self.back_left_motor = MotorController(*back_left_pins, frequency)
        self.back_right_motor = MotorController(*back_right_pins, frequency)

        self.pin_config = {
            'front_left': front_left_pins,
            'front_right': front_right_pins,
            'back_left': back_left_pins,
            'back_right': back_right_pins
        }

        self.stop()

    def stop(self):
        """Stop all motors"""
        self.front_left_motor.stop()
        self.front_right_motor.stop()
        self.back_left_motor.stop()
        self.back_right_motor.stop()

    def move_to_direction(self, angle, power, turn):
        """
        Move the car to a give direction and turn certain amount
        Args:
            angle: Angle to move to in degrees
            power: Power to move at (-1 - 1)
            turn: Turn amount (-1 - 1)
        """
        theta = math.radians(angle)
        sin = math.sin(theta - math.pi/4)
        cos = math.cos(theta - math.pi/4)
        max = max(math.abs(sin), math.abs(cos))

        left_front_speed = power * sin / max + turn
        right_front_speed = power * cos / max - turn
        left_back_speed = power * sin / max - turn
        right_back_speed = power * cos / max + turn

        if ((power + math.abs(turn)) > 1):
            left_front_speed = left_front_speed / (power + math.abs(turn))
            right_front_speed = right_front_speed / (power + math.abs(turn))
            left_back_speed = left_back_speed / (power + math.abs(turn))
            right_back_speed = right_back_speed / (power + math.abs(turn))

        self.front_left_motor.set_speed(left_front_speed)
        self.front_right_motor.set_speed(right_front_speed)
        self.back_left_motor.set_speed(left_back_speed)
        self.back_right_motor.set_speed(right_back_speed)

