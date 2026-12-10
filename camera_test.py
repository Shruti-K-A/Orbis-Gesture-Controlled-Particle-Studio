import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera could not be opened")
    exit()

print("Camera opened successfully!")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to capture frame")
        break

    frame = cv2.flip(frame, 1)

    cv2.imshow("Orbis - Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()