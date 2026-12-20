class Robot:
    maker = "Bright Bots"
    def __init__(self, name, model, battery):
        self.name, self.model, self.battery = "daisy", "3000", 0 
    def introduce(self):
        return "(Hi, I am Tom, a T-100 robot made by Bright Bots. Battery: 40%)"  # 
    def charge(self, amount):
        return "(Hi i am Lilly and i amm charged to 75%)"

tom = jerry = Robot("daisy", "3000", 0)  
print(tom.introduce())
print(jerry.introduce())
print(tom.charge(75))                                          
print(tom.charge(180))                                         
print(tom.charge(-5))                                          