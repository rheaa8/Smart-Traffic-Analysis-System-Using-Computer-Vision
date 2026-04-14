# Smart-Traffic-Analysis-System-Using-Computer-Vision
A computer vision-based system that detects, tracks, classifies, and counts vehicles in real-time using OpenCV. It provides traffic analytics and congestion alerts without requiring deep learning or GPU support.

#Features
Real-time vehicle detection from video
Centroid-based multi-object tracking
Vehicle classification (Bike, Car, Truck)
Direction-based counting (UP / DOWN)
Live traffic statistics overlay
Congestion detection alerts
Runs on standard CPU (no GPU needed)

#Tech Stack
Language: Python 3.8+
Libraries: OpenCV, NumPy
Platform: Windows / Linux / macOS

#How It Works
Pipeline
Video Input – Reads frames from video or camera
Preprocessing
Grayscale conversion
Background subtraction (MOG2)
Thresholding and morphological operations
Detection – Contour detection and filtering
Tracking – Assigns unique IDs using centroid tracking
Classification – Based on bounding box area
Counting – Vehicles counted when crossing virtual lines
Visualization – Displays bounding boxes, counts, and alerts

#Vehicle Classification
Area (px²)	Type
< 1500	Bike
1500–7000	Car
> 7000	Truck

#Project Structure
Smart-Traffic-Analysis/
│── main.py          # Main processing pipeline
│── vehicles.py      # Tracking logic (Car class)
│── vehicle.mp4      # Sample input video
│── README.md

#Output
Bounding boxes around detected vehicles
Vehicle IDs and type labels
Live vehicle count (UP and DOWN)
Congestion alert when traffic exceeds threshold

