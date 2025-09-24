movies = {
    "Avengers": {
        "time": "6:00 PM",
        "categories": {
            "Silver": {"seats": 10, "price": 150},
            "Gold": {"seats": 5, "price": 250},
            "Platinum": {"seats": 3, "price": 400}
        }
    },
    "ABCD": {
        "time": "9:00 PM",
        "categories": {
            "Silver": {"seats": 8, "price": 120},
            "Gold": {"seats": 4, "price": 220},
            "Platinum": {"seats": 2, "price": 350}
            
            
        }
    },
    "ARM":{
      "time": "10: AM",
      "categories": {
          "Silver": {"seats": 8,"price":120},
          "Gold": {"seats":4, "price": 220},
          "Platinum": {"seats":2, "price": 350}
       }
    
   }
    
}



while True:
    
    print("1.show movies")
    print("2. book tickets")
    print("3.exit")

    
    choice = input("enter your choice:")
    
    if choice == "1":
        
        for m in movies:
            
            print(m, movies[m]["time"])
            
            for c in movies[m]["categories"]:
                
                info = movies[m]["categories"][c]
                
                print(c, "Seats:", info["seats"], "Price:", info["price"])
                
                
    elif choice == "2":
        
        movie_name = input("Enter movie name: ")
        
        if movie_name in movies:
            
            category = input("Enter category (Silver/Gold/Platinum): ")
            
            if category in movies[movie_name]["categories"]:
                
                quantity = int(input("Enter number of tickets: "))
                
                if quantity > 4:
                    
                    print("You can only book up to 4 tickets at once.")
                    
                elif movies[movie_name]["categories"][category]["seats"] >= quantity:
                    
                    movies[movie_name]["categories"][category]["seats"] -= quantity
                    
                    total_price = movies[movie_name]["categories"][category]["price"] * quantity
                    
                    print(f"Tickets booked for {movie_name} - {category}")
                    
                    print(f"Show Time: {movies[movie_name]['time']}, Total Price: {total_price}")
                   
                else:
                    
                    print("Not enough seats available in this category")
                    
            else:
                
                print("Category not found")
                
        else:
            
            print("Movie not found")

    elif choice == "3":
        
        print("Thank you for booking!")
        
        break

    else:
        print("Invalid choice")