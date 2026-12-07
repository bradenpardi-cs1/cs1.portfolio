#UserInformation.py

"""This program will prompt the user for their information  
and then display the user information."""

class UserInformation:
    """This class will used to store and print the users
    information"""
    
    def __init__(self, f_name, l_name, address, town, state, email):
        
        self.f_name = f_name
        self.l_name = l_name
        self.address = address
        self.town = town
        self.state = state
        self.email = email
        
    def DisplayName(self):
        """This method will print the user's name when called."""
        self.f_name = self.f_name.upper()
        self.l_name = self.l_name.upper()
        print(f"{self.l_name}, {self.f_name}")
        
        
    def DisplayAddress(self):
        """This method prints the address of the user when called."""
        self.address = self.address.upper()
        self.town = self.town.upper()
        self.state = self.state.upper()
        print(f"{self.address}")
        print(f"{self.town}, {self.state}")
        
    def DisplayEmail(self):
        """This method print the users email when called."""
        self.email = self.email
        print(f"{self.email}")
        
counter = 1
decision = input("Press STOP to end. Press and key + ENTER to continue: ")
decision = decision.upper()
while decision != "STOP":
    user_f_name = input("Enter your first name: ")
    user_l_name = input("Enter your last name: ")
    user_address = input("Enter your street address: ")
    user_town = input("Enter your town: ")
    user_state = input("Enter your state: ")
    user_email = input("Enter your email address: ")
    user = UserInformation(user_f_name, user_l_name, user_address, user_town, user_state, user_email)
    print()
    print(f"User{counter}:")
    user.DisplayName()
    user.DisplayAddress()
    user.DisplayEmail()
    print()
    decision = input("Press STOP to end. Press and key + ENTER to continue: ")
    decision = decision.upper()
    counter += 1
    
    
    
    