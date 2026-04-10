def hotel_chatbot():
    print("HotelBot: Welcome to our hotel ")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "bye":
            print("HotelBot: Thank you for visiting. Have a nice day!")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("HotelBot: Hello! How can I help you?")

      
        elif "family" in user_input and "room" in user_input:
            print("HotelBot: Yes, family rooms are available.")

        elif "non" in user_input and "ac" in user_input:
            print("HotelBot: Non-AC rooms are also available.")

        elif "ac" in user_input:
            print("HotelBot: All rooms have AC.")

        elif "single" in user_input:
            print("HotelBot: Single room costs 1000 per night.")
    
        elif "double" in user_input:
            print("HotelBot: Double room costs 1800 per night.")

        elif "deluxe" in user_input:
            print("HotelBot: Deluxe room costs 2500 per night.")

        elif "room" in user_input:
            print("HotelBot: We have single, double and deluxe rooms.")

        elif "price" in user_input or "cost" in user_input:
            print("HotelBot: Prices start from 1000 per night.")

        elif "book" in user_input:
            print("HotelBot: You can book a room at reception.")

        elif "restaurant" in user_input:
            print("HotelBot: Our restaurant is open 24/7.")

        elif "food" in user_input:
            print("HotelBot: Yes, we have food service.")

        elif "check in" in user_input:
            print("HotelBot: Check-in time is 12 PM.")

        elif "check out" in user_input:
            print("HotelBot: Check-out time is 11 AM.")

        elif "location" in user_input:
            print("HotelBot: We are near city center.")

        elif "contact" in user_input:
            print("HotelBot: Call us at 9876543210.")

        elif "wifi" in user_input:
            print("HotelBot: Free WiFi is available.")

        elif "parking" in user_input:
            print("HotelBot: Yes, free parking is available.")

        elif "breakfast" in user_input:
            print("HotelBot: Breakfast is included.")

        elif "lunch" in user_input:
            print("HotelBot: Lunch is available.")

        elif "dinner" in user_input:
            print("HotelBot: Dinner is available.")

        elif "menu" in user_input:
            print("HotelBot: We have veg and non-veg options.")

        elif "payment" in user_input:
            print("HotelBot: We accept upi, card, net banking.")

        elif "upi" in user_input:
            print("HotelBot: Yes, UPI is accepted.")

        elif "card" in user_input:
            print("HotelBot: Credit and debit cards accepted.")

        elif "cancel" in user_input:
            print("HotelBot: You can cancel booking 24 hours before.")

        elif "refund" in user_input:
            print("HotelBot: Refund will be processed in 3 days.")

        elif "clean" in user_input:
            print("HotelBot: Rooms are cleaned daily.")

        elif "housekeeping" in user_input:
            print("HotelBot: Housekeeping is available.")

        elif "extra bed" in user_input:
            print("HotelBot: Extra bed is available for 500.")

        elif "kids" in user_input:
            print("HotelBot: Kids below 5 stay free.")

        elif "pets" in user_input:
            print("HotelBot: Pets are not allowed.")

        elif "gym" in user_input:
            print("HotelBot: Gym is available.")

        elif "pool" in user_input:
            print("HotelBot: Swimming pool is available.")

        elif "laundry" in user_input:
            print("HotelBot: Laundry service is available.")

        elif "pickup" in user_input:
            print("HotelBot: Pickup service available on request.")

        elif "airport" in user_input:
            print("HotelBot: Airport is 10 km away.")

        elif "station" in user_input:
            print("HotelBot: Railway station is 5 km away.")

        elif "late check in" in user_input:
            print("HotelBot: Late check-in is allowed.")

        elif "early check in" in user_input:
            print("HotelBot: Early check-in depends on availability.")

        elif "offer" in user_input or "discount" in user_input:
            print("HotelBot: We have seasonal discounts.")

        elif "booking online" in user_input:
            print("HotelBot: You can book from our website.")

        elif "manager" in user_input:
            print("HotelBot: Manager is available at reception.")

        elif "complaint" in user_input:
            print("HotelBot: Please contact reception.")

        elif "security" in user_input:
            print("HotelBot: 24/7 security is available.")

        elif "timing" in user_input:
            print("HotelBot: Hotel is open 24 hours.")

        elif "facilities" in user_input:
            print("HotelBot: We provide WiFi, food, parking and more.")

        else:
            print("HotelBot: Sorry, I did not understand.")

hotel_chatbot()




