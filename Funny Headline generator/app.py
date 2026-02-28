import random

subjects = ["Ranveer Singh", "Salman Khan", "Ranbir Kapoor", "Deepika Padukone", "Amitabh Bachchan" , "Shah Rukh Khan", "Priyanka Chopra", "Alia Bhatt", "Hrithik Roshan", "Kareena Kapoor" "Elon Musk", "Jeff Bezos", "Bill Gates", "Mark Zuckerberg", "Warren Buffett", "Oprah Winfrey", "Larry Page", "Sergey Brin", "Tim Cook", "Sundar Pichai", "Satya Nadella" , "Ronaldo", "Lionel Messi", "Neymar", "Kylian Mbappé", "Mohamed Salah", "Kevin De Bruyne", "Virat Kohli", "Sachin Tendulkar", "M.S. Dhoni", "Rohit Sharma"]

actions = [" is spotted with ", " is seen with ", " is rumored to be dating ", " is in a relationship with ", " is hanging out with " , " played at ekandra stadium in ", " is spotted at the beach in ", " is seen at a restaurant in ", " is rumored to be dating ", " is in a relationship  " , " is hanging out with " , " found at a party with ", " is spotted at a club with ", " is seen at a concert with ", " is rumored to be dating ", " is in a relationship with ", " is hanging out with "]

things_at_places = ["a beautiful woman", "a famous actor", "a celebrity couple", "a well-known model", "a popular singer" , "spotify arena", "a beach", "a fancy restaurant", "a romantic date", "a cozy cafe" , "a lively party", "a trendy club", "a music concert", "a romantic getaway", "a luxurious hotel", "a scenic location" ,"final match", "a football stadium", "a cricket ground", "a tennis court", "a golf course" , "a basketball arena", "a boxing ring", "a wrestling match", "a marathon race"]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    thing_at_place = random.choice(things_at_places)

    headline = f" Breaking News : {subject} {action} {thing_at_place}"
    print(headline)
    user_input = input("Press Enter to generate another headline...")
    if user_input.lower() == "exit":
        print("Exiting the headline generator. Goodbye!")
        break