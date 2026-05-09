# Q11. Create a text file containing student marks. Read the file and display the topper, average marks, and students scoring below average.
# 1. Create file
with open('marks.txt', 'w') as f:
    f.write("krishna:85,Boby:72,Chintu:91,Devid:65,Elish:78")

# 2. Process data
with open('marks.txt', 'r') as f:
    marks = {n: int(m) for n, m in (x.split(':') for x in f.read().split(','))}

avg = sum(marks.values()) / len(marks)
topper = max(marks, key=marks.get)

# 3. Output
print(f"Topper: {topper} ({marks[topper]})")
print(f"Average: {avg:.1f}")
print("Below Average:", [n for n, m in marks.items() if m < avg])
#--------------------- output:---------------------
# Topper: Chintu (91)
# Average: 77.8
# Below Average: ['krishna', 'Boby', 'Devid']