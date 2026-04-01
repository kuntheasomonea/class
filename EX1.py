class Pet:
    def __init__(self, name):
        self.name = name       
        self.hunger = 5        
        self.energy = 5        
        self.happiness = 5     
     
    def feed(self):
        self.hunger -= 1       
        self.happiness += 1   
        print(f"{self.name} has been fed!")
    
    def play(self):
        self.energy -= 2       
        self.happiness += 2    
        print(f"{self.name} is playing!")
    
    def sleep(self):
        self.energy += 3      
        self.hunger += 1       
        print(f"{self.name} is sleeping!")

    def status(self):
        print(f"{self.name}'s Status -> Hunger: {self.hunger}, Energy: {self.energy}, Happiness: {self.happiness}")

my_pet = Pet("Buddy")

my_pet.status()  
my_pet.feed()     
my_pet.play()    
my_pet.sleep()    
my_pet.status()   