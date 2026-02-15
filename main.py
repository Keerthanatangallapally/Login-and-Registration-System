import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "users.txt")


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
    def show_user(self):
        print(f'Username: {self.username}')
    
class AuthManager:
    def __init__(self):
        self.users = []
        self.load_from_file()
    def register_user(self):
        username = input('Username: ')
        for user in self.users:
            if user.username == username:
                print('Username already exists!')
                return

        password = input('password: ')

        new_user = User(username, password)
        self.users.append(new_user)
        self.save_to_file()
        print('User registered successfully!')
    def login_user(self):
        username = input('Enter Username: ')
        password = input('Enter Password: ')
        for user in self.users:
            if user.username == username and user.password == password:
                print('Login Success!')
                return
        print('Failure!')
    def save_to_file(self):
        with open(FILE_PATH,'w')as file:
            for user in self.users:
                file.write(f'{user.username},{user.password}\n')
    def load_from_file(self):
        try:
            with open(FILE_PATH,'r')as file:
                lines = file.readlines()
                for line in lines:
                    username,password = line.strip().split(',')
                    user = User(username,password)
                    self.users.append(user)
        except FileNotFoundError:
            pass
def main():
    am = AuthManager()

    while True:
        print('\n--Login System--')
        print('1.Register')
        print('2.Login')
        print('3.Exit')

        choice = input('Enter your choice: ')

        if choice == '1':
            am.register_user()
        elif choice == '2':
            am.login_user()
        elif choice == '3':
            print('Close..')
            break
        else:
            print('Invalid choice')

main()


