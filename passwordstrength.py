password = input('Enter a password:').strip()

if len(password) < 8:
    print('weak password')
    
else:
    print('strong password')
    
    