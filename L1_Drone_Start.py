import time
import djitellopy

drone = djitellopy.Tello()
drone.connect()
sn = drone.query_serial_number()
print(sn)
