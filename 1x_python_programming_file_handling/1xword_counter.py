with open ('sample.txt' ,'r') as file :
    content = file.read()

total_chars = len(content)

total_words = len(content.split())

print (f"Total words: {total_words}")
print (f"Total characters: {total_chars}")

#this code didnt run successful and i did research but it wasnt successfull