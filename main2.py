import pandas as pd
from abc import ABC, abstractmethod

df=pd.read_csv('hotels.csv',dtype={"id": str})
df_cards=pd.read_csv('cards.csv',dtype=str).to_dict(orient='records')
df_cards_security=pd.read_csv('card_security.csv',dtype=str)

class Hotel:
    watermark="The real estate company"
    def __init__(self,hotel_id):
        self.hotel_id=hotel_id
        self.name=df.loc[df["id"]==self.hotel_id,"name"].squeeze()

    def book(self):
        """Book a hotel by changing its availability to no"""
        df.loc[df['id']==self.hotel_id,'available']="no"
        df.to_csv('hotels.csv',index=False)

    def available(self):
        """Check if a hotel has been available"""
        availability=df.loc[df['id']==self.hotel_id,'available'].squeeze()
        if availability=="yes":
            return True
        else:
            return False

    @classmethod
    def get_hotel_count(cls,data):
        return len(data)

    def __eq__(self,other):
        if self.hotel_id==other.hotel_id:
            return True
        else:
            return False

class Ticket(ABC):

    @abstractmethod
    def generate(self):
        pass

class ReservationTicket(Ticket):
    def __init__(self,customer_name,hotel_object):
        self.customer_name=customer_name
        self.hotel=hotel_object

    def generate(self):
        content=f"""
        Thank you for reservation!
        Here are the details:
        Name={self.customer_name}
        Hotel name={self.hotel.name}"""
        return content

    @property
    def the_customer_name(self):
        name=self.customer_name.strip()
        name=name.title()
        return name

    @staticmethod
    def convert(amount):
        return int(amount) * 1.2


class CreditCard:
    def __init__(self,number):
        self.number=number

    def validate(self,expiration,holder,cvc):
        card_data = {"number":self.number,"expiration":expiration,"holder":holder,"cvc":cvc}
        if card_data in df_cards:
            return True
        else:
            return False

class SecureCreditCard(CreditCard):

    def authenticate(self,given_password):
        password=df_cards_security.loc[df_cards_security['number']==self.number,"password"].squeeze()
        if password == given_password:
            return True
        else:
            return False

class SpaHotel(Hotel):
    def spa_package(self):
        pass

class SpaReservation:
    def __init__(self,customer_name,spa_hotel_object):
        self.customer_name=customer_name
        self.hotel=spa_hotel_object

    def generate(self):
        content=f"""
        Thank you for Spa reservation!
        Here are the Spa details:
        Name={self.customer_name}
        Hotel name={self.hotel.name}"""
        return content



print(df)
hotel_id=input("enter id of the hotel")
hotel=Hotel(hotel_id)
if hotel.available():
    credit_card=SecureCreditCard(number="1234567890123456")
    if credit_card.validate(expiration="12/26",holder="JOHN SMITH",cvc="123"):

        if credit_card.authenticate(given_password="mypass"):

            hotel.book()
            name=input("enter reservation name")
            reservation_ticket=ReservationTicket(customer_name=name,hotel_object=hotel)
            print(reservation_ticket.generate())
            spa = input("Do u want to book your spa hotel?")
            if spa == "yes":
                spa_hotel=SpaHotel(hotel_id=hotel.hotel_id)
                spa_hotel.spa_package()
                spa_reservation_ticket = SpaReservation(customer_name=name, spa_hotel_object=spa_hotel)
                print(spa_reservation_ticket.generate())

        else:
            print("invalid credentials")
    else:
        print("Payment problem")
else:
    print("hotel not available")