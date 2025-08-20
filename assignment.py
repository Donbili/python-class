def reminder(event):
    print(f'you set a reminder about{event}')
    
    reminder('workout')
    
    
class Flight:
    def __init__(self, flight_id, status):
        self.flight_id = flight_id
        self.status = status
        
    def status_message(self):
        print(f'Flight {self.flight_id} has {self.status}')
        
        flight = Flight('NGT 929', 'landed')
        flight.status_message()