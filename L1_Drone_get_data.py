import time
import djitellopy

drone = djitellopy.Tello()
drone.connect()

battery = drone.get_battery()
