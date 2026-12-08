# Both the ipynb file and the py file are the same, please choose only one file to submit
# # MCON 141 — Strings and Lists Homework
# YOUR NAME HERE :
#
# Homework | Target: 120 minutes for a proficient student
#
# Work progressively. The final problems combine earlier skills in new ways.
#
# - Use Python 3 in Pyzo or IDLE.
# - Save and submit this completed .py file. Write explanations and observed test results in comments. Run each exercise and test your code. In Pyzo, use the # %% cell markers to run sections individually.
# - Use the methods and programming constructs already taught in class.
# - Expected outputs are examples, not implementation solutions.

# ## Reference — tools you already know
#
# - s[0], s[-1], len(s): First character, last character, length (check for empty input before indexing)
# - for ch in s, in: Visit characters; test membership (substring in a string, whole element in a list)
# - s.lower(), s.upper(), s.strip(): Return normalized text; save the result if needed
# - s.count(x), s.find(x): Count nonoverlapping occurrences; first index or -1
# - s.replace(old, new): Return text with replacements
# - s.split(): Return a list of whitespace-separated words
# - " / ".join(words): Return a string from a list of strings
# - items.append(x), items.remove(x), items.clear(): Modify a list; remove only an existing item
# - len(items), items[i], for item in items: Count, access and visit list elements
#
# Strings cannot be changed in place. Lists can. Assignment binds a variable to an object; reassignment does not change the old object. Use familiar functions, parameters, returns, loops, decisions and accumulators. No new Python features are needed. Punctuation remains part of a word unless the question explicitly says otherwise.
#
# For each programming problem:
# - Identify input and output.
# - Trace a small example by hand.
# - Write a short plan in the provided Markdown cell.
# - Implement and test your code.

# %%
# ## 1. Warm-up: repair a label — 10 min
#
# Problem
#
# Given label = "  ROOM-7  ", create a cleaned lowercase label, replace the hyphen with a space, and display the first and last characters and the length of the final label. Also display the original label unchanged.
#
# Expected behavior
#room 7
#r
#7
#5
#" ROOM-7 "
# Final label: room 7; first: r; last: 7; length: 6.

# Your plan / explanation
#
# - Input: word:" ROOM-7 "
# - Output:same word in lowercase: room 7
# - Approach:I will use: .lower(), .strip(), .split(), .join('')

label = "  ROOM-7  "
# Your code here
original= label
label = label.lower()
label= label.strip()
label= label.replace("-", " ")
print(label)
print(label[0])
print(label[-1])
print(len(label))
print(original)

# Add and run your own tests here.
#my results:
#room 7
#r
#7
#6
# %%
# ## 2. Inspect a message — 10 min
#
# Problem
#
# Write inspect_message(text) to return the index of the first ! and the number of ? characters. Return both values.
#
# Expected behavior
#
# "Hi?! Really?" → (3, 2); "Hello" → (-1, 0).

# Your plan / explanation
#
# - Input: a sentance:"Hi?! Really?"
# - Output: the index of the exclaimaition mark and the count of question marks: (3, 2) and (-1,0)
# - Approach:by using text.find and text.count

def inspect_message(text):
    first_exclaimation= text.find("!")
    question_mark= text.count("?")

    return first_exclaimation, question_mark

print(inspect_message("Hi?! Really?"))
print(inspect_message("Hello"))


# Add and run your own tests here.
#my results:
#(3, 2)
#(-1, 0)
# %%
# ## 3. Build a display label — 15 min
#
# Problem
#
# Write make_label(text) to split a phrase into words, convert each word to uppercase, collect the converted words in a new list, and return a string with  /  between words. Do not change the original text.
#
# Expected behavior
#
# "  blue   sky " → "BLUE / SKY"; "" → "".

# Your plan / explanation
#
# - Input:a sentence: " blue   sky "
# - Output:same sentence without spaces and a / in between the words: BLUE / SKY
# - Approach:I will use: .upper(), .strip()," / ".join

def make_label(text):
    text= text.upper().strip()
    print(text)
    text_split= text.split()
    text_split= " / ".join(text_split)
    return text_split


print(make_label(" blue   sky "))
print(make_label(" "))
# Add and run your own tests here.
#my results:
#BLUE   SKY
#BLUE / SKY
#


# %%
# ## 4. Count words with a particular beginning — 15 min
#
# Problem
#
# Write count_starting(words, letter) to count nonempty words whose first character matches the given letter, ignoring case. The letter argument is always one character.
#
# Expected behavior
#
# ["Apple", "", "ant", "pear"], "A" → 2; [], "a" → 0.

# Your plan / explanation
#
# - Input:list of words
# - Output:2,0
# - Approach:make an accumulator and for every word that begins with that letter the accumulator adds one and once every item on the list has been checked it declares how many times that letter started a word.

def count_starting(words, letter):
    count=0
    for word in words:
        if word != "":
            word=word.title()
            if letter in word[0]:
                count +=1
    return count
print(count_starting(["Apple", "", "ant", "pear"], "A"))
print(count_starting(["Apple", "", "ant", "pear"], "a"))

# Add and run your own tests here.
#my results:
#2
#0
# %%
# ## 5. Find the shortest eligible word — 15 min
#
# Problem
#
# Write shortest_eligible(words) to return the shortest word containing at least three characters. Keep the first in a tie. Return an empty string if none qualify.
#
# Expected behavior
#
# ["I", "garden", "cat", "dog"] → "cat"; ["a", "to"] → "".

# Your plan / explanation
#
# - Input:string of words
# - Output:the shortest one
# - Approach:create a loop that evaluates each word and determines if it has 3 or more letters and if it is shorter than the previously examined word
words=["I", "garden", "cat", "dog"]
def shortest_eligible(words):
    shortest= ""
    for word in words:
        if len(word)>= 3:
            if (len(word) < len(shortest)) or(shortest==""):
                shortest=word
    return shortest
print(shortest_eligible(words))





# Add and run your own tests here.
#my results:
#cat

# %%
# ## 6. Debug a word cleaner — 15 min
#
# Problem
#
# The function should return a new list containing lowercase versions of all nonempty cleaned entries. Run the buggy code. Record expected and actual output, trace the variables using print or Pyzo, explain the cause, and correct it. Test an empty list too.
#
# Expected behavior
#
# [" A ", " ", " B "] → ["a", "b"].

# Your plan / explanation
#
# - Input:list thats uppercase and spacy
# - Output:lowercase and no spaces
# - Approach: loop through and skip any blanks, then lower and strio the letters youre adding to result

def clean_entries(entries):
    result = []
    for entry in entries:
        if entry != " ":
            result.append(entry.lower().strip())
    return result

print(clean_entries([" A ", " ", " B "]))

# Add and run your own tests here.
#my results:['a', 'b']

# %%
# ## 7. Create a guest list without duplicates — 20 min
#
# Problem
#
# Write unique_guests(text) to split a whitespace-separated string of names, normalize each to lowercase, and return a list containing each name only once, in first-appearance order. Use membership and append.
#
# Expected behavior
#
# "Mia Ava MIA Leo ava" → ["mia", "ava", "leo"]; "" → [].

# Your plan / explanation
#
# - Input: list that has multiples in lowercase and uppercase
# - Output:uniform list with each name written once
# - Approach:lowercase everything and create a new list. evaluate each word and only put one of each into the new list.

def unique_guests(text):
    final_list=[]
    text=text.lower()
    text_list= text.split()
    for word in text_list:
        if word not in final_list:
            final_list.append(word)
    return final_list


print(unique_guests("Mia Ava MIA Leo ava"))

# Add and run your own tests here.
#my results:['mia', 'ava', 'leo']

# %%
# ## 8. Build a guest-list report — 20 min
#
# Problem
#
# Write main() to repeatedly ask for a guest list until it contains at least one name. Call your unique_guests function. Ask for a one-character initial (repeat until the stripped input has length 1). Call count_starting and shortest_eligible using the unique list. Display the unique names joined with commas, the number of unique guests, the count matching the initial, and the shortest eligible name (or a clear message if none). Test with two different inputs, including invalid input.
#
# Expected behavior
#
# Names: Mia Ava MIA Leo; initial: m → mia, ava, leo; total 3; matching 1; shortest eligible mia.

# Your plan / explanation
#
# - Input:
# - Output:
# - Approach:

def main():
    guest= input("enter a guest list: ")
    while guest.strip() == "":
        guest= input("Please enter at least one name: ")
    unique_list= unique_guests(guest)
    initial= input("please enter a one-character initial: ").strip()
    while len(initial) != 1:
        initial= input("Please enter a 1 character initial: ").strip()
    matching= count_starting(unique_list, initial)
    shortest= shortest_eligible(unique_list)
    unique_names= ", ".join(unique_list)
    print(unique_names)
    print(len(unique_list))
    print(matching)
    if shortest == "":
        print("No eligible names")
    else:
        print(shortest)


# Uncomment when ready:
main()

# Add and run your own tests here.
#my results: 3, 0, mia

# How much time did you spend on this topic ? I didnt time myself but more than expected.
# How do you feel about the topic of Strings ? I am not comfortable with them yet. I felt like this was a very hard homework.
