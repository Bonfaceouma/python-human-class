class Human ():
    def __init__(self):
        self.name = None
        self.human_hobies = [] 

    def get_human_name(self):
        self.name = input('please enter your name :')
        

    def human_hobbies(self):
        for i in range(1,4):
           human_hobby = input('type your three hobies please :')
           self.human_hobies.append(human_hobby) 
        print(self.human_hobies)  
         
    def show_human_information(self):
        self.get_human_name()
        self.human_hobbies()
        print(self.name)

person = Human()

person.show_human_information()