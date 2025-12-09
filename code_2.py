import cv2
import datetime
import openpyxl  # Assuming you have openpyxl installed for Excel operations

# Initialize person counter
person_count = 0
# Initialize frame counter
frame_count = 0

# Load pre-trained person detection classifier (Haar Cascade)
classifier = cv2.CascadeClassifier("X:/Drive 1/notes sem 8/major project/haarcascade_frontalface_default.xml")

# Initialize video capture from a camera or video file
# url = 'http://192.168.249.15:8080/video'
cap = cv2.VideoCapture(0) # You can replace 0 with the video file path

# Excel file setup (modify as needed)
filename = "person_count_data.xlsx"
wb = openpyxl.Workbook()  # Create a new workbook
ws = wb.active  # Select the active worksheet

# Set headers for the data
ws.cell(row=1, column=1).value = "Timestamp"
ws.cell(row=1, column=2).value = "Person Count"

# Function to write data to Excel file
def write_to_excel(timestamp, person_count):
    next_row = ws.max_row + 1  # Get the next available row
    ws.cell(row=next_row, column=1).value = timestamp
    ws.cell(row=next_row, column=2).value = person_count
    wb.save(filename)  # Save the workbook

# Start time for tracking 5-minute intervals
start_time = datetime.datetime.now()

while True:
    # Read a frame from the video source
    ret, frame = cap.read()

    if not ret:
        break

    # Convert the frame to grayscale for detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect persons in the frame
    persons = classifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Draw rectangles around detected persons
    for (x, y, w, h) in persons:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Update person count
    person_count = len(persons)

    # Display the current person count
    cv2.putText(frame, f"Persons: {person_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Display the frame
    cv2.imshow("Person Counter", frame)

    # Increment frame counter
    frame_count += 1

    # Check if 5 minutes have passed (adjust the interval as needed)
    if (datetime.datetime.now() - start_time).seconds / 30 >= 1:
        # Capture timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Write data to Excel file
        write_to_excel(timestamp, person_count)

        # Reset frame counter and start time for next interval
        frame_count = 0
        start_time = datetime.datetime.now()

    # Exit the loop if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release video capture and close OpenCV windows
cap.release()
cv2.destroyAllWindows()

# Save the Excel file (already done within the write_to_excel function)
# wb.save(filename)