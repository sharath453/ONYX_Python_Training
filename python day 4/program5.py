import random
from datetime import datetime, timedelta

def generate_appointments(n):
    all_appointments = []
    for i in range(n):
        base_time = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
        random_hours = random.randint(0, 8)
        random_minutes = random.randint(0, 59)
        appointment = base_time + timedelta(hours=random_hours, minutes=random_minutes)
        all_appointments.append(appointment.strftime("%I:%M %p"))
    print("Appointments between 9 AM and 5 PM:")
    for time in all_appointments:
        print(time)

generate_appointments(5)
