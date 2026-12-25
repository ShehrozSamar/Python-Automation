import cv2
import face_recognition

# Reference image path (replace with your actual path)
reference_image_path = f"E:\Python\Python_Automation\reference_image.jpg"

# Image paths (replace with actual paths to your images)
images_to_compare = [f"E:\Python\Python_Automation\image_{i}.jpg" for i in range(50)]

# Print image paths for verification (optional)
for image_path in images_to_compare:
    print(f"Loading image: {image_path}")

# Load the reference image
reference_image = cv2.imread(reference_image_path)

# Load the known face encoding for the reference image
reference_face_encoding = face_recognition.face_encodings(reference_image)[0]  # Assuming only one face

# Process each image and compare it to the reference image
for image_path in images_to_compare:
    image = cv2.imread(image_path)  # Check for `None` return value
    if image is not None:
        # Find faces in the image to compare
        face_locations = face_recognition.face_locations(image)
        face_encodings = face_recognition.face_encodings(image, face_locations)

        for face_encoding in face_encodings:
            # Compare faces
            match = face_recognition.compare_faces([reference_face_encoding], face_encoding)[0]

            if match:
                print(f"Found matching face in {image_path}")
            else:
                print(f"No matching face found in {image_path}")
    else:
        print(f"Image not found: {image_path}")  # Handle missing images
