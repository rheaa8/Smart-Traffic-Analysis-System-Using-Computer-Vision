# Smart Traffic Analysis System Using Computer Vision

## Description
A computer vision-based system that detects, tracks, classifies, and counts vehicles in real-time using OpenCV. It provides traffic analytics and congestion alerts without requiring deep learning or GPU support.

---

## Features
- Real-time vehicle detection from video  
- Centroid-based multi-object tracking  
- Vehicle classification (Bike, Car, Truck)  
- Direction-based counting (UP / DOWN)  
- Live traffic statistics overlay  
- Congestion detection alerts  
- Runs on standard CPU (no GPU needed)  

---

## Tech Stack
- Language: Python 3.8+  
- Libraries: OpenCV, NumPy  
- Platform: Windows / Linux / macOS  

---

## How It Works

### Pipeline
1. Video Input – Reads frames from video or camera  
2. Preprocessing  
   - Grayscale conversion  
   - Background subtraction (MOG2)  
   - Thresholding and morphological operations  
3. Detection – Contour detection and filtering  
4. Tracking – Assigns unique IDs using centroid tracking  
5. Classification – Based on bounding box area  
6. Counting – Vehicles counted when crossing virtual lines  
6. Visualization – Displays bounding boxes, counts, and alerts  

---

## Vehicle Classification

| Area (px²) | Type  |
|------------|------|
| < 1500     | Bike |
| 1500–7000  | Car  |
| > 7000     | Truck |

---

## Project Structure
Smart-Traffic-Analysis/
│── main.py # Main processing pipeline
│── vehicles.py # Tracking logic (Car class)
│── vehicle.mp4 # Sample input video
│── README.md


---

## Output
- Bounding boxes around detected vehicles  
- Vehicle IDs and type labels  
- Live vehicle count (UP and DOWN)  
- Congestion alert when traffic exceeds threshold  
