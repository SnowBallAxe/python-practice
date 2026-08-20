class User:
    def __init__(self, first_name, last_name, **user_info):
        self.first_name = first_name.title()
        self.last_name = last_name.title() 
        self.user_info = user_info

    def describe_user(self):
        print(f"User: {self.first_name} {self.last_name}")
        for key, value in self.user_info.items():
            print(f"{key}: {value}")

    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}!")