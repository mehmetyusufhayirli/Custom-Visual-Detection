import cv2
from ultralytics import YOLO

def main():
    # 1. Initialize the custom trained model
    model_path = 'best.pt'
    model = YOLO(model_path)

    print("--- Advanced Debugger System: Custom Class Colors ---")
    print("Registered model classes:")
    print(model.names)

    # 2. Initialize the video capture (0 for built-in webcam)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open the camera setup.")
        return

    print("Camera is running live... Press 'q' key to terminate the window.")

    # Strict BGR color mapping configuration
    color_map = {
        'MASTER': ((0, 255, 0), 3),
        'UNKNOWM PERSON': ((0, 0, 255), 2),
        'IPHONE cell phone': ((0, 255, 255), 2),
        'SAMSUNG cell phone': ((255, 0, 0), 2),
        'BOTTLE': ((255, 0, 255), 2)
    }

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 3. Predict frame with confidence threshold filter at 0.35
        results = model.predict(source=frame, conf=0.35, iou=0.45, show=False, verbose=False)

        # 4. Extract outputs and allocate bounding box colors dynamically
        for r in results:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                class_name = model.names[int(box.cls[0])]

                # Fetch allocated color and stroke configuration
                color, stroke = color_map.get(class_name, ((0, 165, 255), 2))

                # Draw bounding box rectangle
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, stroke)

                # Format text tag overlay with solid background fill
                label = f"{class_name} {conf*100:.0f}%"
                label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)
                cv2.rectangle(frame, (x1, y1 - 22), (x1 + label_size[0], y1), color, cv2.FILLED)
                cv2.putText(frame, label, (x1, y1 - 6), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

        # Display output feed inside OpenCV window
        cv2.imshow('Debugger Mode: Accurate Class Colors', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Debugger system terminated successfully.")

if __name__ == '__main__':
    main()