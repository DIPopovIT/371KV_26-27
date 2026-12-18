import djitellopy
import time
import cv2

drone = djitellopy.Tello()
drone.connect()
drone.streamon()
get_frame = drone.get_frame_read()

drone.turn_motor_on()
key =-1
while key != ord("q"):
    img = get_frame.frame
    if key == ord("s"):
       cv2.imwrite("sample_frame.png",img=img) 
    cv2.imshow("IMG",img)
    key = cv2.waitKey(30)
    
drone.turn_motor_off()
drone.streamoff()
