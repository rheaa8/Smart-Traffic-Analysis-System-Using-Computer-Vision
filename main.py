import cv2
import numpy as np
import vehicles
import time

# 1. Initialize Video Capture
# CHANGE THIS FILENAME if your video is named differently
cap = cv2.VideoCapture("vehicle.mp4")

# Get width and height of video
w = cap.get(3)
h = cap.get(4)
frameArea = h * w
areaTH = frameArea / 500  # Sensitivity for detection (Adjust if needed)

# Lines for counting (Screen divided into 5 parts)
line_up = int(2 * (h / 5))
line_down = int(3 * (h / 5))

# Limits for counting area
up_limit = int(1 * (h / 5))
down_limit = int(4 * (h / 5))

# Background Subtractor
fgbg = cv2.createBackgroundSubtractorMOG2(detectShadows=True)

# Variables
cars = []
max_p_age = 5
pid = 1
cnt_up = 0
cnt_down = 0

font = cv2.FONT_HERSHEY_SIMPLEX

print("Starting Vehicle Classification System...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # 2. Pre-processing
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    fgmask = fgbg.apply(gray)
    
    # Binarize and clean noise
    ret, imBin = cv2.threshold(fgmask, 200, 255, cv2.THRESH_BINARY)
    mask = cv2.morphologyEx(imBin, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))

    # 3. Find Contours
    contours0, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 4. Tracking Logic
    for cnt in contours0:
        area = cv2.contourArea(cnt)
        
        if area > areaTH:
            # Tracking
            m = cv2.moments(cnt)
            cx = int(m['m10'] / m['m00'])
            cy = int(m['m01'] / m['m00'])
            x, y, w_box, h_box = cv2.boundingRect(cnt)

            new = True
            
            # Check existing cars
            for i in cars:
                if abs(x - i.getX()) <= w_box and abs(y - i.getY()) <= h_box:
                    new = False
                    i.updateCoords(cx, cy)
                    
                    # COUNTING Logic
                    if i.going_UP(line_down, line_up):
                        cnt_up += 1
                        print(f"ID: {i.getId()} went UP (Departing) at {time.strftime('%H:%M:%S')}")
                    elif i.going_DOWN(line_down, line_up):
                        cnt_down += 1
                        print(f"ID: {i.getId()} went DOWN (Arriving) at {time.strftime('%H:%M:%S')}")
                    break
                
                # Cleanup finished cars
                if i.getState() == '1':
                    if (i.getDir() == 'down' and i.getY() > down_limit) or (i.getDir() == 'up' and i.getY() < up_limit):
                        i.setDone()
                
                if i.timedOut():
                    index = cars.index(i)
                    cars.pop(index)
                    del i

            # Add new car
            if new:
                p = vehicles.Car(pid, cx, cy, max_p_age)
                cars.append(p)
                pid += 1

            # --- VISUALIZATION & CLASSIFICATION ---
            cv2.rectangle(frame, (x, y), (x + w_box, y + h_box), (0, 255, 0), 2)
            
            # CLASSIFICATION LOGIC (Based on pixel area)
            # Tweak these numbers (2000, 8000) based on your specific video zoom level!
            object_area = w_box * h_box
            vehicle_type = "Car"
            color_text = (0, 255, 0) # Green
            
            if object_area < 1500: 
                vehicle_type = "Bike"
                color_text = (255, 255, 0) # Cyan
            elif object_area > 7000:
                vehicle_type = "Truck"
                color_text = (0, 0, 255) # Red
            
            # Draw Labels
            cv2.putText(frame, f"ID:{str(pid)} {vehicle_type}", (x, y - 5), font, 0.5, color_text, 1, cv2.LINE_AA)

    # 5. Draw UI
    # Counting Lines
    cv2.line(frame, (0, line_up), (int(w), line_up), (255, 0, 0), 2)
    cv2.line(frame, (0, line_down), (int(w), line_down), (0, 0, 255), 2)
    
    # Stat Background
    cv2.rectangle(frame, (0, 0), (250, 100), (50, 50, 50), -1)
    
    # Stats Text
    cv2.putText(frame, f'UP (Departing): {cnt_up}', (10, 30), font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.putText(frame, f'DOWN (Arriving): {cnt_down}', (10, 60), font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    
    # Congestion Warning
    active_cars = len(cars)
    cv2.putText(frame, f'Active Vehicles: {active_cars}', (10, 90), font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    
    if active_cars > 8: # If more than 8 cars are on screen
        cv2.putText(frame, "HEAVY TRAFFIC DETECTED", (int(w/2)-100, 50), font, 1.0, (0, 0, 255), 3, cv2.LINE_AA)

    cv2.imshow('Smart Traffic Analysis', frame)
    
    # Quit on ESC or q
    k = cv2.waitKey(30) & 0xff
    if k == 27 or k == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()