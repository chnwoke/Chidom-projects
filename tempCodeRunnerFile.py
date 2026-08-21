correct_username = "admin"
correct_password = "1234"
max_attempts = 4
while max_attempts > 0:
    username = input('Enter username:') 
    if username != correct_username:
        max_attempts -= 1
        print('Incorrect username. Try again.')
        continue
    else:
        break
else:
        print('Account locked.')
        exit()
while max_attempts > 0:
    password = input('Enter password:')
    if password != correct_password:
        max_attempts -= 1
        print('Incorrect password. Try again.')
        continue
    else:
        print('Login successful!')
        break
else:
        print('Account locked.')
        exit()