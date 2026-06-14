sequence = input("Enter the sequence: ")

# validate first
for char in sequence:
    if char not in "ATGC":
        print("Invalid sequence!")
        break

else:
    # only runs if sequence is valid
    length = len(sequence)
    a_count = sequence.count("A")
    t_count = sequence.count("T")
    g_count = sequence.count("G")
    c_count = sequence.count("C")
    gc_content = (g_count + c_count) / length * 100
    at_content = (a_count + t_count) / length * 100
    print("GC content: ", gc_content, "%")
    print("AT content: ", at_content, "%")

for char in sequence:
    if char in "ATGC":
        complement = {"A": "T", "T": "A", "G": "C", "C": "G"}
        print( complement[char], end="")