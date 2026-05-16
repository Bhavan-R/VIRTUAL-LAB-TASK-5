import time

# Correct credentials
correct_username = "admin"
correct_password = "12345"

max_attempts = 3
lock_time = 10   # seconds

attempts = 0

while True:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login Successful")
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        print("Incorrect username or password")

        if remaining > 0:
            print("Attempts remaining:", remaining)

        if attempts >= max_attempts:
            print("\nToo many failed attempts")
            print("Access restricted for", lock_time, "seconds")

            time.sleep(lock_time)

            print("\nSystem unlocked. Try again.")
            attempts = 0