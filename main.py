from vex import *

# VEX V5 Configuration
brain = Brain()
optical_20 = Optical(Ports.PORT20)
motor_5 = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)  # Change PORT5 if plugged into another port

# Turn on built-in optical sensor light
optical_20.set_light(LedStateType.ON)

# Start pointer in the middle (between Red and Green)
motor_5.set_position(0, DEGREES)

while True:
    if optical_20.is_near_object():
        hue = optical_20.hue()

        # Green gear -> Point RIGHT (45°) to Green, wait, return to middle
        if hue > 90 and hue < 150:
            motor_5.spin_to_position(45, DEGREES)
            wait(1, SECONDS)
            motor_5.spin_to_position(0, DEGREES)

        # Red gear -> Point LEFT (-45°) to Red, wait, return to middle
        elif hue < 30 or hue > 330:
            motor_5.spin_to_position(-45, DEGREES)
            wait(1, SECONDS)
            motor_5.spin_to_position(0, DEGREES)

    wait(0.1, SECONDS)
