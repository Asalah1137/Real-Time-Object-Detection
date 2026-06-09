# Import the libraries

import cv2                        
from ultralytics import YOLO      

# Load the YOLO model

model = YOLO("yolov8n.pt")

#  Open the webcam
# If you have multiple cameras, try 1, 2, etc.
cap = cv2.VideoCapture(0)

# Check if the webcam opened successfully
if not cap.isOpened():
    print("ERROR: Could not open webcam!")
    exit()


#  Set camera resolution fqor better performance 
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)    
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)   


# --- STEP 5: Print instructions for the user ---

print("=" * 50)
print("  Real-Time YOLOv8 Object Detection")
print("  Press 'q' to quit")
print("=" * 50)


#  he main loop : read, detect, display, repeat 

while True:
   
    ret, frame = cap.read()

    if not ret:
        print("ERROR: Cannot read frame from camera!")
        break

    results = model(frame, verbose=False, conf=0.6)

   
    annotated_frame = results[0].plot()


    # Show the frame in a window 
    cv2.imshow("YOLOv8 Object Detection", annotated_frame)

    #  Check if user pressed 'q' to quit 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting...")
        break

# Clean up before exiting

cap.release()
cv2.destroyAllWindows()
print("Program ended successfully.")