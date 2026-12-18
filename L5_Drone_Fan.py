import djitellopy
import time 

drone = djitellopy.Tello()
drone.connect()

drone.turn_motor_on()
timer1_time = 5 #seconds
old_time = time.time()
while time.time() - old_time < timer1_time:
    last_time = timer1_time - (time.time() - old_time)
    if last_time%1: 
        print(f"{last_time}s")
drone.turn_motor_off()
