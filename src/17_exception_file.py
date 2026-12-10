try: 
    with open("missing_file.csv", "r") as f:
        data = f.read()
        
except FileNotFoundError:
    with open("src/MISSING_FILE.csv", "r") as f:
        data = f.read()

finally: 
    print("cleanup complete")