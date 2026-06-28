class Greeter:
    def __init__(self, message: str = "Hello World") -> None:
        self.message = message

    def greet(self) -> None:
        print(self.message)


def main() -> None:
    greeter = Greeter()
    greeter.greet()


if __name__ == "__main__":
    main()
