from models import Owners, session #Need the Users model to create and search for users
#need the sesssion to add users to our db


#Create Login function
#get email and password from user
#check database for owner with the given email
#if you find an owner, check if the found owners password is the same as the given password
#if so return user
def login(user_credentials):

    try:
        user = session.query(Owners).where(Owners.email==user_credentials['email']).first() #Trying to find a user with this email
        if user and user.password == user_credentials['password']:
            print(f'Successfully logged in {Owners.name}')
            return user
        else:
            print("Invalid email or password")
            return None
    except Exception as e:
        print("An error occured while trying to log you in.")
        print(e)
        return None

#Create Register function
#get all info required to create an owner from the user
#try and create an Owner from the info (will fail if email is already in user)
#if you succeed return user
#except error and print message

def register_user(user_data):
    """ this fucntion will recieve a dictionary called user_data
    and will create a Users object from this data and store the object to the db
    user_data = {
        name: str,
        phone: str,
        email: str,
        password: str

    returns new_user object on success 
    returns none on failure
    }"""

    try:
        new_user = Owners(**user_data) #unpacks the dictionary directly into the Class to create a model
        session.add(new_user)
        session.commit()
        print("User successfully created")
        return new_user
    except Exception as e:
        print("An error occured while trying to create the owner")
        print(e)
        return None
    
def login(user_credentials):
    """Takes in a dictionary user_credentials
    Searches for a user using given email
    evaluates if that user's password is the same as the password given
    if so returns the user object
    else returns invalid login

    user_credentials = {
    email: str,
    password: str}"""

    try:
        user = session.query(Owners).where(Owners.email==user_credentials['email']).first() #Trying to find a user with this email
        if user and user.password == user_credentials['password']:
            print(f'Successfully logged in {user.email}')
            return user
        else:
            print("Invalid email or password")
            return None
    except Exception as e:
        print("An error occured while trying to log you in.")
        print(e)
        return None

