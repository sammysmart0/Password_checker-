import string
import hashlib

def check_pwd(entry):
	has_upper = False
	has_lower = False
	has_special = False
	has_digits = False
	long_enough = False
	if len(entry) >= 8:
		long_enough = True
#	long_enough = len(entry) >= 8
	
	for char in entry:
		 if char.isupper():
		 	has_upper = True
		 elif char.islower():
		 	has_lower = True
		 elif char.isdigit():
		 	has_digits = True
		 elif char in string.punctuation:
		 	has_special = True
		 	
	score = 0
	for rule in [has_upper,  has_lower,  has_special, has_digits, long_enough]:
		if rule:
			score += 1
			
	print("Upper:", has_upper)
	print("Lower:", has_lower)
	print("Digit:", has_digits)
	print("Special:", has_special)
	print("Long:", long_enough)
	print("Score:", score)
			
	if score <= 2:
		return 'weak'
	elif 3 <= score <= 4:
		return 'medium' 
	else :
		return 'strong'
			
			
password = input('Enter your password: ')
hashed = hashlib.sha256(password.encode()).hexdigest
print ('hashed password: ', hashed)
print ('strength: ',  check_pwd(password))
