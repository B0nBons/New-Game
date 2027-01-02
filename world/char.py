# wahoo character class and all of that

class Character:
    def __init__(self, name): # NOTE NOTE might add a seperate level func that will scale stats
        self.health = 100
        self.defense = 10
        self.speed = 20
        self.offense = 10
        self.name = name # so if you wanna be called tim, char class will use tim
        self.level = 1 # upon init, user is level 1/??

    def change_level(self, change):
        # NO protection against losing levels, unless losing level causes level to become <= 0
        if (self.level + change) < 1: # im doing less than 1 since 1 is the baseline, englished kind of badly, but tis what tis
            print("ERROR: LEVEL BELOW 0. LEVEL WILL BE SET TO 1.")
            self.level = 1
            return True
            # return jus to stop the func
        elif change > 0:
            print(f"Your level increased! {self.level} -> {self.level + change}")
            self.level += 1
            return True
        # should be all the error handling, DO NOT PASS A NEGATIVE TO THIS

    def change_stat(self, stat, amount):
        if amount < 0:
            print(f"{stat.title()} decreased by {stat}; now at ") # i just realised this wont work and will have to be if statements
            # stat decr; not doing temp stat changes in this, rather get main functional things working instead
        elif amount > 0:
            pass
            # stat inc
        else:
            print("But nothing changed.")
            # should never run but fun lil easter egg i suppose?
    
    def change_gear(self):
        pass

    def dump_save(self):
        pass

    def 
    # to be ran when user quits