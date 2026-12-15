from vex import *

# Setup drive motors and optical sensor (Port 20)
brain = Brain()
left_motor = Motor(Ports.PORT1, False)
right_motor = Motor(Ports.PORT2, True)
optical_20 = Optical(Ports.PORT20)

optical_20.set_light(LedStateType.ON)

while True:
    if optical_20.is_near_object():
        # Green -> Rotate the whole car RIGHT
        if optical_20.color() == Color.GREEN:
            left_motor.spin_for(FORWARD, 180, DEGREES, wait=False)
            right_motor.spin_for(REVERSE, 180, DEGREES)
            wait(1, SECONDS)

        # Red -> Rotate the whole car LEFT
        elif optical_20.color() == Color.RED:
            left_motor.spin_for(REVERSE, 180, DEGREES, wait=False)
            right_motor.spin_for(FORWARD, 180, DEGREES)
            wait(1, SECONDS)

    wait(0.1, SECONDS)
