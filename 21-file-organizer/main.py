from pathlib import Path  # Standard-library path handling
folder = Path(input("Enter folder path: "))  # Create a path object
if not folder.is_dir():  # Check that the folder exists
    print("Folder does not exist.")
else:
    for file in folder.iterdir():  # Visit items in the folder
        if file.is_file():  # Process files, not folders
            extension = file.suffix.lower().replace(".", "") or "other"  # Find extension
            destination = folder / extension  # Create destination path
            destination.mkdir(exist_ok=True)  # Create folder if needed
            file.rename(destination / file.name)  # Move file into folder
    print("File organization complete.")
