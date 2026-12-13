import time  # Standard-library module for time measurements
input("Press Enter to start...")  # Wait for the user
start_time = time.time()  # Record the starting timestamp
input("Press Enter to stop...")  # Wait until the user stops
end_time = time.time()  # Record the ending timestamp
elapsed = end_time - start_time  # Subtract timestamps
print("Elapsed seconds:", round(elapsed, 2))  # round() and print() are built-ins
