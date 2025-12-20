class Human:
    """Simple interactive human data collector.

    Stores `name` and `hobbies` on the instance. Methods prompt the user
    and set instance attributes (no return values), keeping the script
    simple for interactive use.
    """

    def __init__(self):
        self.name = None
        self.hobbies = []

    def collect_name(self):
        """Prompt until a non-empty name is provided and store it."""
        while True:
            n = input("Please enter your name: ").strip()
            if n:
                self.name = n
                break
            print("Name cannot be empty. Please try again.")

    def collect_hobbies(self, count: int = 3):
        """Prompt for `count` hobbies and store them in `self.hobbies`."""
        self.hobbies = []
        for i in range(1, count + 1):
            while True:
                hobby = input(f"Hobby #{i}: ").strip()
                if hobby:
                    self.hobbies.append(hobby)
                    break
                print("Hobby cannot be empty. Please try again.")
        print(self.hobbies)

    def show_human_information(self):
        """Run the interactive collection and print the collected name."""
        self.collect_name()
        self.collect_hobbies()
        print(self.name)


person = Human()
person.show_human_information()