poem = ["Roses are red", 
        "Voilets are blue", 
        "Python is fun", 
        "And so are you."]

with open("Poem.txt", "w") as f: 
    for line in poem:
        f.write(line+ "\n")
    
with open("Poem.txt", "r") as f:
    print("Poem written to file successfully")
    print("Reading back from poem.txt:")
    for i in f:
        print(i.strip())
