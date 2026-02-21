import os
import shutil

# Change this path to your Downloads folder
source_folder = r"C:\Users\Divya\Downloads"

pdf_folder = os.path.join(source_folder, "PDF")
image_folder = os.path.join(source_folder, "Images")
doc_folder = os.path.join(source_folder, "Documents")

# Create folders if not exist
for folder in [pdf_folder, image_folder, doc_folder]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# Move files
for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    if os.path.isfile(file_path):
        if file.endswith(".pdf"):
            shutil.move(file_path, pdf_folder)
        elif file.endswith((".jpg", ".png")):
            shutil.move(file_path, image_folder)
        elif file.endswith(".docx"):
            shutil.move(file_path, doc_folder)

print("Files Organized Successfully!")