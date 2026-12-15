from vex import *

# Setup motors and optical sensor
brain = Brain()
left_motor = Motor(Ports.PORT1, False)
right_motor = Motor(Ports.PORT2, True)
collector = Motor(Ports.PORT5, False)
optical_3 = Optical(Ports.PORT3)

optical_3.set_light(LedStateType.ON)

while True:
    # If an object is right in front of the sensor
    if optical_3.is_near_object():
        left_motor.stop()
        right_motor.stop()

        # Green = collect it
        if optical_3.color() == Color.GREEN:
            collector.spin_for(FORWARD, 90, DEGREES)

        # Red = ignore / turn away
        elif optical_3.color() == Color.RED:
            left_motor.spin_for(FORWARD, 180, DEGREES)

    # Otherwise, keep driving forward
    else:
        left_motor.spin(FORWARD)
        right_motor.spin(FORWARD)

    wait(0.1, SECONDS)
