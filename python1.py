
def greet(fx):
    def mfx():
        print("Welcome")
        fx()
        print("Bye")
    return mfx


@greet
def hello():
    print("Hello World !")

hello()
hello()

