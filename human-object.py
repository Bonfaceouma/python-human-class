class Human ():
    def __init__(self):
        self.name = 'boni'
        self.human_hobies = [] 

    def get_human_name(self):
        human_name = input('please enter your name :')
        self.name = human_name 

    def get_human_hobbies(self):
        for i in range(1,3):
           human_hobby = input('type your three hobies please :')
           self.human_hobies.append(human_hobby) 
        self.print_human_hobies() 

    def print_human_hobies(self):
       # del self.human_hobies[1]  
       print(self.human_hobies)  
         
    def display_name(self):
        self.get_human_name()
        self.get_human_hobbies()
        print(self.name)

person = Human()

person.display_name()