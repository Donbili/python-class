import re

text = 'i love python programming'
t = re.search("python", text)
if t:
    print("we have a match")
else:
    print("no Match")
    
t = re.search("zo", text)
print(t)

text2 = ' lorem ipsum dolor sit amet consectetur adipisis elit.'
myText = re.findall('i',text2)
print(myText)

txt = "good morning"
txt2 = re.sub("morning", "evening", txt)
# if you want to ignore case sensitive
txt2 = re.sub("Morning", "evening", txt, flags=re.IGNORECASE)
print(txt2)

ourtext = "Lorem ipsum dolor sit amet consectetur adipisis elit"
src = input('Find:')
rep = input('replace:')
sr = re.sub(src, rep, ourtext, flags=re.I)
print(sr)

a = "Hello python world!"
# match pattern at the begining 
result = re.match(r"Hello", a)

if result:
    print("Matched:", result.group())
else:
    print("No match")
    
    
    
    result = re.match(r"python", a)

if result:
    print("Matched:", result.group())
else:
    print("No match")
    
    l