import threading

def greet(who, what_language):
    if what_language == "en":
        print("Hello " + who)
    elif what_language == "fr":
        print("Bonjour " + who)
    else:
        print("Shake hand of ", who)


t1 = threading.Thread(
    target=greet,
    kwargs={
        "who": "John",
        "what_language": "en"
    }
)

t2 = threading.Thread(
    target=greet,
    kwargs={
        "who": "Marie",
        "what_language": "fr"
    }
)
t1.start()
t2.start()