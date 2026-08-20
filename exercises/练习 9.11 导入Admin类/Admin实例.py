from admin import User, Admin, Privileges

admin_user = Admin('John', 'Doe', location='New York', age=30)
admin_user.greet_user()
admin_user.privileges.show_privileges()