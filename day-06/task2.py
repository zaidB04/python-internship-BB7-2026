# Day 6 - Task 2: Closure Function - Greeting

def make_greeting(language):

    def greet(name):
        if language.lower() == "hindi":
            print("Namaste,", name)
        else:
            print("Hello,", name)

    return greet


english_greeting = make_greeting("english")
hindi_greeting = make_greeting("hindi")

english_greeting("Arshil")
hindi_greeting("Arshil")