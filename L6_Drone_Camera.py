import djitellopy
import time
import cv2

drone = djitellopy.Tello()
drone.connect()
drone.streamon()
get_frame = drone.get_frame_read()

drone.turn_motor_on()

timer1_time = 50 #seconds
old_time = time.time()

while time.time() - old_time < timer1_time:
    last_time = timer1_time - (time.time() - old_time)
    img = get_frame.frame
    cv2.imshow("IMG",img)
    cv2.waitKey(30)
    
drone.turn_motor_off()
drone.streamoff()
