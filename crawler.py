import os

def find_python_files(folder_path):
    # This list will store all the files we find
    found_files = []
    
    # Walk through every folder and subfolder
    for root, dirs, files in os.walk(folder_path):
        # Check each file one by one
        for file in files:
            # Only keep files that end with .py
            if file.endswith('.py'):
                # Join the folder path and filename together
                full_path = os.path.join(root, file)
                # Add it to our list
                found_files.append(full_path)
                # Print it so we can see it
                print(full_path)
    
    return found_files

# This runs only when you start this file directly
if __name__ == "__main__":
    folder = input("Enter the folder path to scan: ")
    find_python_files(folder)