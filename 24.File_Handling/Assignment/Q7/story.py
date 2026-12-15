#Question 7
with open("story.txt", "r", encoding="utf-8") as story:
    story_words = story.read()
story_words = story_words.split()
print(f"Total words: {len(story_words)}")