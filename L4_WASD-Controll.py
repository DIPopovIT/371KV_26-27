import djitellopy
import time
import keyboard

drone = djitellopy.Tello()
freq = 20
roll,pitch,h,yaw = 0,0,0,0
old_time = time.time()
speed = 60

drone.connect()
battery = int(drone.get_battery())
print(f"{battery}%")
if battery > 20:
    drone.takeoff()
while keyboard.is_pressed("esc") == False:
    roll,pitch,h,yaw = 0,0,0,0
    if keyboard.is_pressed("w"):
        pitch = speed
    elif keyboard.is_pressed("s"):
        pitch = -speed
    if keyboard.is_pressed("a"):
        roll = -speed
    elif keyboard.is_pressed("d"):
        roll = speed
    if keyboard.is_pressed("q"):
        yaw = -speed
    elif keyboard.is_pressed("e"):
        yaw = speed
    if keyboard.is_pressed("u"):
        h = speed
    elif keyboard.is_pressed("h"):
        h = -speed
    delta_time = time.time() - old_time
    if delta_time >= 1/freq:
        drone.send_rc_control(roll,pitch,h,yaw)
        old_time = time.time()
drone.land()
    
    
