#Question 6
with open("notes.txt", "r", encoding="utf-8") as notes:
    notes_len = notes.readlines()
print(f"Total lines: {len(notes_len)}")
