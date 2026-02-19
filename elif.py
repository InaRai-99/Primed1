from pathlib import Path
file_path = Path("data.csv")
if file.suffix == ".txt":
    print("Text File")
elif file.suffix == ".csv":
    print("CSV File")
else:    
    print("Unknown File Type")