#import random
import random
#import string to use string
import string

#initialize string digits,alphabets,and punctuations as characters
characters = string.ascii_letters+string.digits+string.punctuation
#ask user to input the length of password
number = int(input("Enter the length of the password to generate: "))

#generate random password
generate_password = "".join(random.choice(characters) for i in range(number))
#print the generated password
print(generate_password)