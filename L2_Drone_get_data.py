import time
import djitellopy

drone = djitellopy.Tello()
drone.connect()
old_time = time.time()
while time.time() - old_time < 30:
    ratio = drone.query_wifi_signal_noise_ratio()
    print(f"{time.time() - old_time} : {ratio}")
 