score=0
print("Q1. Where is the capital of india ?")
print("""
A. new delhi
B. hedrabad
C. gandhinagar
D. chennai
""")
ans= input("enter your optional:")
if ans.lower()=='a':
    print("correct answer")
    score+=2
else:
    print("incorrect answer")
    score-=1

print("Q2. Where is the capital of jharkhand ?")
print("""
A. new delhi
B. ranchi
C. gandhinagar
D. chennai
""")
ans= input("enter your optional:")
if ans.lower()=='b':
    print("correct answer")
    score+=2
else:
    print("incorrect answer")
    score-=1

print("Q3. Where is the capital of gujarat ?")
print("""
A. new delhi
B. hedrabad
C. gandhinagar
D. chennai
""")
ans= input("enter your optional:")
if ans.lower()=='c':
    print("correct answer")
    score+=2
else:
    print("incorrect answer")
    score-=1

print("Q4. Where is the capital of odisha ?")
print("""
A. new delhi
B. hedrabad
C. gandhinagar
D. bhuneshwar
""")
ans= input("enter your optional:")
if ans.lower()=='d':
    print("correct answer")
    score+=2
else:
    print("incorrect answer")
    score-=1

print("Q5. Where is the capital of uttarakhand ?")
print("""
A. dehradun
B. hedrabad
C. gandhinagar
D. chennai
""")
ans= input("enter your optional:")
if ans.lower()=='a':
    print("correct answer")
    score+=2
else:
    print("incorrect answer")
    score-=1

print("________________________________________________")
print("score:" , score," /10")
print("__________________________________________________________")
