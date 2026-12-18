import cv2
contours = []
max_area = 0, max_id = -1

for id in range(0,len(contours),1):
    area_now = cv2.contourArea(contours[id])
    if max_area < area_now:
        max_area = area_now
        max_id = id

#or

sorted_contour = max(contours, key = cv2.contourArea)