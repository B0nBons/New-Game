# wahoo character class and all of that

class Character:
    def __init__(self, name): # NOTE NOTE might add a seperate level func that will scale stats
# NOTE if i want to use this for enemies, add keyargs and errror catching for bad stats
        self.max_health = 100 # will scale proportionatly according to level, prolly later
        self.health = 100
        self.defense = 10
        self.speed = 20
        self.attack = 10 # why did i name ts offense
        self.name = name # so if you wanna be called tim, char class will use tim
        self.level = 1 # upon init, user is level 1/??
        # NOTE maybe add default weapon and armor init? might make logic weird later on if theres nothing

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
            # RIGHT HERE SHOULD BE ALL THE STAT INCREASES AND SUCH
            return True
        # should be all the error handling, DO NOT PASS A NEGATIVE TO THIS

# THE MAIN STATS NOTE NOTE NOTE
# health
# defense
# speed
# attack
# NO MAGIC STATS, PASSIVES/ABILITIES, ETC

    def change_stat(self, stat, amount):
        stat = stat.lower().strip() # just in case i do bad input
        if stat == "health":
            if self.health - amount <= 0:
                print(f"Oh no! You've run out of health!")
                return False
                # false/true should be evaluated within context, so if stat passed is healthy, check for true/false to signify gameover
            elif amount > 0:
                if amount + self.health >= self.max_health:
                    print(f"You healed to max.")
                    self.health = self.max_health # i hate classes
                    return True
                else:
                    print(f"You healed {amount}; now at {self.health + amount}")
                    self.health += amount
                    return True
            elif amount < 0:
                # since we initally check if health - lost hp causes a loss, this only needs to do 1 calc of what hp is when non fatal hit is taken
                if self.health / amount >= 25:
                    print(f"You took a heavy hit; now at {self.health + amount}") # we do + amount bc amount will be negative, - a neg is pos
                    self.health += amount
                    retrun True # i forgot to add return trues/falses
                else:
                    print(f"You took a light hit; now at {self.health + amount}") # light hit
                    self.health += amount
                    return True
            else:
                print("And yet, nothing changed.")
                return True
                # just in case.............. i guess
        # THIS ENTIRE BLOCK ABOVE IS ONLY FOR HEALTH - BELOW IS FOR DEFENSE!!!!

        elif stat == "defense":
            if self.defense - amount <= 0: # cap def min at 1
                print(f"Your defense majorly drops; it is now at 1.")
                self.defense = 1
                return True
            # NOTE look over this logic later, i think this statement needs better proofing(?)
        # NOTE make sure to do if amoun tis zero via else statement
        elif amount > 0:
            # and now we have to add in a func that will calc max values for hp/def. AHAEURHEUHFEAH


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