# Movie recommendation system

action_movies = ["Avengers", "Batman", "John Wick"]
comedy_movies = ["Mr. Bean", "The Mask", "Jumanji"]
horror_movies = ["Conjuring", "Insidious", "Nun"]

print("Movie Genres: action, comedy, horror")

choice = input("Enter your favorite genre: ").lower()

if choice == "action":
    print("Recommended Movies:")
    for movie in action_movies:
        print("-", movie)

elif choice == "comedy":
    print("Recommended Movies:")
    for movie in comedy_movies:
        print("-", movie)

elif choice == "horror":
    print("Recommended Movies:")
    for movie in horror_movies:
        print("-", movie)

else:
    print("Sorry! Genre not found.")