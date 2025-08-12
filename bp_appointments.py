from models import Owners, Pets, Vets, session, Appointments
from datetime import datetime

#IMPORTANT when creating an appointment, it is required to convert the date string
# "YYYY-MM-DD" int a python date object

date_format = "%Y-%m-%d" #This will be used to format your date

#Syntax for date conversion

# new_date = datetime.strptime("Date String", date_format)
#example
today = datetime.strptime("2025-08-08", date_format)


def create_appointment(current_user):
    print("Who is this Appointment for?")
    for pet in current_user.pets:
        pet.display()
    choice = input("Enter Pet name: ")

    pet = session.query(Pets).where(Pets.name.ilike(choice), Pets.owner_id==current_user.id).first()
    if pet:
        print(f"Who do you wish to see {pet.name}")
        all_vets = session.query(Vets).all()
        for vet in all_vets:
            print("-------------------------")
            vet.display()
        vet_name = input("Enter Vet Name: ")
        vet = session.query(Vets).where(Vets.name.ilike(vet_name)).first()
        if vet:
            appointment_date = input(f"When would you like {pet.name} to see {vet.name}: (YYYY-MM-DD) ")
            notes = input(f"What's going on with {pet.name}? ")
            date_obj = datetime.strptime(appointment_date, date_format) #converting date string to datetime object to be stored in db

            new_apt = Appointments(pet_id=pet.id, veterinarian_id=vet.id, appointment_date=date_obj, notes=notes)
            session.add(new_apt)
            session.commit()
            print(f"{pet.name} is all set to see {vet.name} on {appointment_date}!")
            return
        else:
            print("Invalid vet name.")
    else:
        print("Invalid Pet option.")
            
#view appoints
def view_appointments(current_user):
    for pet in current_user.pets:
        print(f"{pet.name}'s Appointments:")
        for appointment in pet.appointments:
            print("--------------------")
            appointment.display()
            

#Reschedule appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#Select an appointment by id
#ask user for new date
#convert date
#update the appointment date
#commit changes
def reschedule_appointment(current_user):
    view_appointments(current_user)
    choice = input("Select appointment by id: ")
    appointment = session.get(Appointments, choice) #test if I can get away with not converting to int
    if appointment and appointment.pet.owner_id == current_user.id: #check to see if the pet's owner is current user
        new_date = input("Enter new date: (YYYY-MM-DD) ")
        new_date = datetime.strptime(new_date, date_format)
        appointment.appointment_date = new_date
        session.commit()
        print(f"Rescheduled appointment for {new_date}")
    else:
        print("Invalid selection.")

#Complete appointments
#Show appointments with ids (Loop over current user pets, loop over pets appointments e.g nested loop)
#query the appointment by id
#change appointment.status to 'complete"
#print success message

def complete_appointment(current_user):
    view_appointments(current_user)
    choice = input("Select appointment by id: ")
    appointment = session.get(Appointments, choice) #test if I can get away with not converting to int
    if appointment and appointment.pet.owner_id == current_user.id: #check to see if the pet's owner is current user
        appointment.status = 'Complete'
        session.commit()
        print("Successfully completed appointment!")
        print("--------------------------------------")
        appointment.display()
    else:
        print("Invalid Selection")