import time  # Standard-library timing module
sample = "Python makes learning programming fun"  # Sentence to copy
print("Type this sentence:", sample)
start = time.time()  # Start timer
typed = input("Your typing: ")  # Capture typed sentence
end = time.time()  # Stop timer
seconds = max(end - start, 0.01)  # Avoid division by zero
words = len(typed.split())  # Count typed words
wpm = words / (seconds / 60)  # Convert to words per minute
correct = sum(a == b for a, b in zip(sample, typed))  # Count matching characters
accuracy = correct / max(len(sample), 1) * 100  # Calculate percentage
print("Time:", round(seconds, 2), "seconds")
print("Words per minute:", round(wpm, 1))
print("Character accuracy:", round(accuracy, 1), "%")
