'''Welcome to Earth adventure. This is a simple yet complex survival game.
One thing that surprised me was how easy it was, it wasn't necessarilly easy, but I did think it would have been harder.
Some challenges included making specific events for specific starting areas, and making them work.
The only help that I got was some ideas, most of my classmates made trivia games, and I wanted to build something a little different.
Amazed. This is how I'm feeling, not only because of the complexity, but because of just how many lines of code this game has in it.
I'm not sure what I would add, I am kind of out of ideas now.'''

from random import choice #for random events
shelter=False #for shelter, decides whether you have a home yet or not
hp=100 #health level
attributes=[] #buffs/debuffs you may get. Doesn't really do much.
#Begin game with password
while True:
  password=input("Do you want to play the game? yes/no: ") #password
  if password.lower()=="yes":
    break
    #if password is yes, exit the loop and begin the game
  elif password.lower()=="no":
    exit("You didn't want to play the game...")
    #if password is no, exit the repl
  else:
    print("Type yes/no.")
    #if password is neither yes nor no, tell the user to type yes or no
#select start location
start=input("Would you like to start in a tundra, forest, desert, or ocean? ")
if start.lower()=="tundra":
  print("Okay, hope you like the cold!") #if it is tundra, start in a tundra
elif start.lower()=="desert":
  print("Don't get too hot now, ok?") #if it is desert, start in a desert
elif start.lower()=="forest":
  print("Nature's most wonderful creation!") #if it is forest, start in a forest
elif start.lower()=="ocean":
  print("A big body of water, cool.") #if it is ocean, start in an ocean
else:
  print("Alright, I don't understand this so I'm sending you to the forest.")
  start="forest" #if it is something else, put them in a forest


while True:
  gender=input("Choose a gender (male/female) ") #choose the gender of your character
  if gender.lower()=="male":
   print("OK!") #if input is male, print ok and move on
   break
  elif gender.lower()=="female":
   print("OK!") #if gender is female, print ok and move on
   break
  else:
   print("That's not a gender!") #if gender is not male or female, make the user choose again.

print("Story: you are a survivor in a(n)",start,"and you are going to need to survive in this world. starvation and dehydration aren't the only thing to fear around here...") #story
print()

#starting items for each start location
if start.lower()=="ocean":
  inventory=["Raft","Rebreather","Oar","Cooked Salmon","Bottle of freshwater"] #inventory
  print("Your inventory:",inventory) #ocean beginner items

elif start.lower()=="forest":
  inventory=["Hatchet","Stone Spear","Bottle of freshwater","Carrot","Leaves"] #inventory
  print("Your inventory:",inventory) #forest beginner items

elif start.lower()=="tundra":
  inventory=["Fur Coat","Bottle of freshwater","Cooked Polar Bear","Rocks","Frozen Rock Spear"] #inventory
  print("Your inventory:",inventory) #tundra beginner items

elif start.lower()=="desert":
  inventory=["Desert Hat","Bottle of freshwater","Ice","Handfan","Throwing Rocks"] #inventory
  print("Your inventory:",inventory) #desert beginner items

print()
print("Day 1\n") #day 1 beginning

#actions for each biome

if start.lower()=="forest": #forest actions
  action=input("What would you like to do?\t A: hunt animals B: make shelter C: find your way out of the forest, put anything else to sleep: ")
  if action.lower()=="a":
    print("You found a wild Bear! unfortunately, you were not strong enough to fight the bear...") #bear stronger than you
    print("Health -50, new hp is",hp-50)
  elif action.lower()=="b":
    print("You have created a shelter with leaves.")
    inventory.remove("Leaves") #no more leaves
    print("Inventory:",inventory)
    shelter=True
  elif action.lower()=="c":
    print("This forest is endless, you will never get out of here at this rate. You had to drink some water because the trip dehydrated you.")
    inventory.remove("Bottle of freshwater") #no more water due to dehydration
    print("Inventory:",inventory) #show inventory
  else:
    print("You decided to sleep.")

elif start.lower()=="tundra": #tundra actions
  action=input("What would you like to do?\t A: hunt animals B: find a cave, put anything else to sleep: ") 
  if action.lower()=="a":
    print("You found and killed a polar bear since you were able to hide in the snow! You are now cold...")
    print("Health-10=",hp-10) #you are very very cold.
    attributes+="cold"
    inventory.append("Raw polar bear")
    print("Your inventory:",inventory)
  elif action.lower()=="b":
    print("You found a cave to hide in!") #you found somewhere to hide. good job
    shelter=True
  else:
    print("You decided to sleep")

elif start.lower()=="desert": #desert actions
  action=input("What would you like to do?\t A: hunt animals B: Find shelter C: eat a cactus, put anything else to sleep: ")
  if action.lower()=="a":
    print("You found a vulture, but it got away... You are now hot from wandering and had to drink some water.")
    attributes+="hot" #you are hot, probably running a fever at this point.
    inventory.remove("Bottle of freshwater")
    print("Your inventory:",inventory)
  elif action.lower()=="b":
    print("You hid under a tree.") #hidey
    tree=True
  elif action.lower()=="c":
    print("A cactus? you shouldn't eat a cactus!")
    print("hp-1000:",hp-1000) #don't eat a cactus...
    exit("Game over...")
  else:
    print("You decided to sleep.")

elif start.lower()=="ocean": #ocean actions
  action=input("What would you like to do?\t A: jump into the water B: Try to find a fish C: try to find land, put anything else to sleep: ") #action
  if action.lower()=="a":
    print("You jumped into the water. But quickly got back onto the raft when you saw something come up from the deep blue.") #scary thing
  elif action.lower()=="b":
    print("You managed to scoop up a fish!")
    inventory.append("raw fish") #you fished for a fish.
    print("Your inventory:",inventory)
  elif action.lower()=="c":
    print("You found an island! at the expense of your oar... and you're also tired...")
    inventory.remove("Oar")
    attributes+="tired"
    print("Your inventory:",inventory) #show inventory
    shelter=True #set shelter to true
  else:
    print("You decided to sleep.") #sleep

print()
print("Day 2\n") #day 2 beginning

if start.lower()=="ocean": #day 2 ocean
  if shelter==False:
    print("You drifted to an island! you decided to go to sleep after finding a small cave.")
  elif shelter==True:
    print("You found a small cave for shelter. You decided to get some rest.")

elif start.lower()=="forest": #day 2 forest
  if shelter==True:
    print("You are tired, so you decided to go to sleep.")
    if "tired" in attributes:
      attributes.remove("tired")
  else:
    print("You made a shelter under a tree and went to sleep")
    if "tired" in attributes:
      attributes.remove("tired")
    else:
      pass

elif start.lower()=="tundra": #day 2 tundra
  if shelter==True:
    print("You went to sleep within your cave.")
  else:
    print("You decided to find a cave, and went to sleep.")
    if "tired" in attributes: 
      attributes.remove("tired") #you slept, you are no longer tired.
    else:
      pass

elif start.lower()=="desert": #day 2 desert
  if shelter==True:
    print("You waited until night to go and search for a desert cave.")
  elif shelter==False:
    print("You decided to find a tree and wait for night to find a cave.")
else:
  print("Something happened, unfortunate.")

print()
print("Day 3\n") #day 3 beginning

if start.lower()=="ocean": #day 3 ocean
  action=input("You found an ancient coin on the ground with a sign that reads: flip the coin if you dare, if it lands heads you will get a reward, and if not you will wish you hadn't. Do you want to A: flip the coin or B: ignore the coin? ") #coin find
  if action.lower()=="a":
    coinFlip=choice(["Heads","Tails"]) #flip coin
    if coinFlip=="Heads":
      prizes=choice(["Bronze Sword","Cooked Salmon","Hatchet","Furnace"]) #rewards
      print("Your prize is:",prizes)
      inventory.append(prizes)
      print("Your new inventory:",inventory)
    else:
      punishments=choice(["-50 hp","lose 1 item"]) #punishments
      print("You lost, your punishment is:",punishments)
      if punishments=="-50 hp":
        hp-=50 #-50 hp
        print("hp=",hp)
      elif punishments=="lose 1 item":
        itemLoss=choice(inventory)
        inventory.remove(itemLoss) #1 item loss
        print("You lost:",itemLoss)
        print("Your new inventory",inventory)
  else:
    print("You chose to ignore the coin.")

if start.lower()=="desert": #day 3 desert
  action=input("You found an ancient coin on the ground with a sign that reads: flip the coin if you dare, if it lands heads you will get a reward, and if not you will wish you hadn't. Do you want to A: flip the coin or B: ignore the coin? ") #coin find
  if action.lower()=="a":
    coinFlip=choice(["Heads","Tails"]) #game
    if coinFlip=="Heads":
      prizes=choice(["Bronze Sword","Cooked Salmon","Hatchet","Furnace"]) #reward list
      print("You won!")
      print("Your prize is:",prizes) #reward
      inventory.append(prizes)
      print("Your new inventory:",inventory)
    else:
      punishments=choice(["-50 hp","lose 1 item"])
      print("You lost, your punishment is:",punishments)
      if punishments=="-50 hp":
        hp-=50 #hp loss
        print("hp=",hp)      
      elif punishments=="lose 1 item": #item loss
        itemLoss=choice(inventory)
        inventory.remove(itemLoss)
        print("You lost:",itemLoss)
        print("Your new inventory",inventory)
  else:
    print("You chose to ignore the coin.") #don't flip the coin

if start.lower()=="forest": #day 3 forest
  action=input("You found a large door, will you enter? (A: enter, B: ignore) ") #large door entrance
  if action.lower()=="a": #enter door
    door=choice(["Good","Bad"])
    if door=="Good": #good door
      print("You found a Mythril Sword!") #Mythril Sword reward
      inventory.append("Mythril Sword")
      print("Your new inventory:",inventory) 
    else:
      print("You found an evil prophet...") #bad door
      pChoice=choice(["-1000 hp","lose 1 item"])
      if pChoice=="-1000 hp":
        hp-=1000 #super bad outcome
        print("The prophet took away 1000 hp...")
        print("hp=",hp)
        exit("Game over...") #R.I.P.
      elif pChoice=="lose 1 item": #still better than the last, you lost a random item
        itemLoss=choice(inventory)
        print("You lost:",itemLoss)
        inventory.remove(itemLoss) #R.I.P. item, better than -1000 hp though
        print("Your new inventory",inventory)
  else:
    print("You chose to ignore the door.") #don't enter the door

elif start.lower()=="tundra": #day 3 tundra
  action=input("You found a coin in your cave, do you want to flip it? there is a sign that says if it lands on heads you will get a reward. A: flip B: ignore it: ")
  if action.lower()=="a": #flip coin
    coinFlip=choice(["Heads","Tails"])
    if coinFlip=="Heads": #rewards
      prizes=choice(["Bronze Sword","Cooked Salmon","Hatchet","Furnace"])
      print("You won!")
      print("Your prize is:",prizes)
      inventory.append(prizes)
    else: #punishment
      print("You lost, and you felt drained, litterally.")
      hp-=25
      print("-25 hp, new hp:",hp)
  else: #choose not to flip the coin
    print("You chose to ignore the coin, wondering what may happen if you lost.")

print()
print("Day 4\n") #day 4 beginning

print("Realizing you have survived this long, you feel confident and rejuvinated.") #day 4 confidence
hp+=15
print("hp+50=",hp)
print()

if start.lower()=="tundra": #Day 4 tundra
  print("You are feeling confident today, you feel as if you can conquer the world!") 
  action=input("What would you like to do? A: mine for minerals B: make a healing potion C: eat ")
  if action.lower()=="a":
    print("You found a Mythril Sword!")
    inventory.append("Mythril Sword") #lucky find.
    print("Your new inventory:",inventory)
  elif action.lower()=="b":
    print("You have made a medium healing potion, it will heal 50 hp if you drink it.") #you made a potion, good job.
    inventory.append("Medium Healing Potion")
    print("Your new inventory:",inventory)
  elif action.lower()=="c":
    print("You have eaten a narwhal from the ocean, wow, you were really hungry.") #Hmm, a big meal indeed
  else:
    print("You decided to do nothing")

elif start.lower()=="desert":
  print("You are feeling confident today, you feel as if you can conquer the world!")
  action=input("What would you like to do? A: mine for minerals B: make a healing potion C: eat")
  if action.lower()=="a":
    print("You found a Mythril Sword!")
    inventory.append("Mythril Sword") #lucky find
    print("Your new inventory:",inventory)
  elif action.lower()=="b":
    print("You have made a medium healing potion, it will heal 50 hp if you drink it.") #potion
    inventory.append("Medium Healing Potion")
    print("Your new inventory:",inventory)
  elif action.lower()=="c":
    print("You have eaten a dead rat you found in the cave.") #eat a rat??
  else:
    print("You decided to do nothing")

elif start.lower()=="forest": #day 4 forest
  print("You are feeling confident today, you feel as if you can conquer the world!")
  action=input("What would you like to do? A: mine for minerals B: make a healing potion C: eat ") #choose action
  if action.lower()=="a":
    print("You found a Mythril Sword!")
    inventory.append("Mythril Sword") #lucky find
    print("Your new inventory:",inventory)
  elif action.lower()=="b":
    print("You have made a medium healing potion, it will heal 50 hp if you drink it.") #potion
    inventory.append("Medium Healing Potion")
    print("Your new inventory:",inventory)
  elif action.lower()=="c":
    print("You have eaten a carrot from the ground.") #eat a carrot
  else:
    print("You decided to do nothing.")
    
elif start.lower()=="ocean": #day 4 ocean
  print("You are feeling confident today, you feel as if you can conquer the world!")
  action=input("What would you like to do? A: mine for minerals B: make a healing potion C: eat ")
  if action.lower()=="a":
    print("You found a Mythril Sword!")
    inventory.append("Mythril Sword") #lucky find
    print("Your new inventory:",inventory)
  elif action.lower()=="b":
    print("You have made a medium healing potion, it will heal 50 hp if you drink it.") #potion
    inventory.append("Medium Healing Potion")
    print("Your new inventory:",inventory)
  elif action.lower()=="c":
    print("You have eaten a fish from the ocean.") #eat
  else:
    print("You decided to do nothing.")
print()
print("Day 5\n") #day 5 beginning

if start.lower()=="ocean": #day 5 ocean
  print("You were fishing for a fish, and a shark came up to attack you!")
  action=input("What do you do?!?!? A: attack B: flee ") #attack or flee
  if action.lower()=="a":
    print(inventory,"is your inventory, what weapon do you want to use (be careful, it will break)? ")
    weapon=input("Enter an index postion (0 is first item): ")
    weaponChoice=inventory[int(weapon)] #choose weapon
    if weaponChoice=="Cooked Salmon":
      print("You fed the shark a salmon and it left.")
      inventory.remove("Cooked Salmon") #fed the shark
    else:
      print("You used",weaponChoice,"to kill the shark.")
      inventory.remove(weaponChoice) #goodbye weapon
      print("Your new inventory:",inventory)
  else:
    print("You ran back ashore and waited for the shark to leave.") #fleeing

elif start.lower()=="tundra": #day 5 tundra
  print("You were fetching rats in your cave when you found a polar bear.")
  action=input("What do you do?! A: attack B: flee ") #attack or flee
  if action.lower()=="a":
    print("Inventory:",inventory)
    weapon=input("Enter an index position (0 is first item): ")
    weaponChoice=inventory[int(weapon)] #choose weapon
    if weaponChoice=="Fur Coat":
      print("You scared the polar bear because it saw a coat made of its own kind. It didn't want the same to happen to it.")
    elif weaponChoice=="Cooked Polar Bear":
      print("You tried to feed a polar bear a cooked polar bear, surprisingly, it worked.") #polar bear eats polar bear.
      inventory.remove("Cooked Polar Bear")
      print("Your new inventory:",inventory)
    elif weaponChoice=="Bottle of freshwater":
      print("Turns out it only wanted something to drink, it left.")
      inventory.remove("Bottle of freshwater") #you gave the dehydrated bear some water.
      print("Your new inventory:",inventory)
  else:
    print("You had to leave your cave and brave the endless cold, unfortunately, the cold is too much for you...")
    exit("You froze to death...") #you can't leave, you will freeze.

elif start.lower()=="forest": #day 5 forest
  print("A wild boar attacked you!")
  action=input("What do you do?!?!? A: attack B: flee ") #attack or flee?
  if action.lower()=="a":
    print("Your inventory:",inventory)
    weapon=input("Enter an index position (0 is first item): ")
    weaponChoice=inventory[int(weapon)] #choose weapon
    if weaponChoice=="Leaves":
      print("You tried to scare it away with leaves...it didn't work.")
      inventory.remove("Leaves") #leaves don't scare boars.
      print("Your new inventory:",inventory) #show inventory
      hp-=25
      print("hp-25:",hp)
    else:
      print("You scared te wild boar away with",weaponChoice+".")
      inventory.remove(weaponChoice) #the weapon used broke.
      print("Your new inventory:",inventory)
  else:
    print("You ran away from the boar.")
elif start.lower()=="desert": #day 5 desert
  print("A desert eagle attacked you!")
  action=input("What do you do?!?!? A: attack B: flee ") #attack or flee
  if action.lower()=="a":
    print("Your inventory:",inventory)
    weapon=input("Enter an index position (0 is first item): ")
    weaponChoice=inventory[int(weapon)] #choose weapon
    if weaponChoice=="Desert Hat":
      print("You tried to scare it away with a desert hat. It thought you were waving at it, and it didn't attack a nice person.") #you tricked the eagle.
    elif weaponChoice=="Ice":
      print("You threw ice at it, but the ice melted before it even got to the eagle...")
      inventory.remove("Ice")
      hp-=10
      print("hp-10",hp) #you tried to throw ice but it melted instantly and the eagle attacked.
    else:
      print("You managed to scare the eagle away with",weaponChoice+".")
  elif action.lower()=="b":
    print("You ran back into the cave but had to spend the rest of the day there.") #you fled into the cave

print()
print("Day 6\n") #day 6
problemCorrect=0
print("You decided to do some math.") #math day
print("You will do 3 problems, if you get them all correct, you will get a reward.")

print()

p1Solve=input("What is 2^2? ") #problem 1
if p1Solve=="4":
  print("Correct!")
  problemCorrect+=1
else:
  print("Incorrect...")

print()

problem2Solve=input("What are the first 3 digits of pi? (include the decimal point) ") #problem 2
if problem2Solve=="3.14":
  print("Correct!")
  problemCorrect+=1
else:
  print("Incorrect")

print()

problem3Solve=input("What is the square root of 25? ") #problem 3
if problem3Solve=="5": 
  print("Correct")
  problemCorrect+=1
else:
  print("Incorrect")
if problemCorrect==3:
  print("You did it!")
  hp+=250
  print("hp+250:",hp) #reward for being smart

print()
print("Day 7\n") #day 7
print("You have officially survived 1 week!") #1 week message
print("You decide to begin making your way to the boss area.") #begin going to boss

def find(movement): #this is a simple function to decide whether you are going the right way for the boss arena or not.
  if movement.lower()=="south": #parameters: movement
    return "You are going the right way" #returns to tell you that you are going the right way
  else: 
    return "You are going the wrong way!" #returns to tell you that you are going the wrong way.
while True:
 direction=input("Which direction will you go? north, south, east or west: ") #ask what direction you will go (south is correct way)
 print(find(direction)) #arguements: direction
 if find(direction)=="You are going the right way":
   break
 else:
   print("try again.") #if you go the wrong way, say to try again.


print()
print("Day 8\n") #day 8
action=input("Do you want to fight the boss, or leave it alone? a=fight b=leave: ") #ask if you want to fight the boss or not.
if action.lower()=="a":
 def boss(bossWeapon,weapon): #simple function for the boss battle (if you decide to fight it)
   print("Boss has",bossWeapon)
   if bossWeapon=="Mythril Sword": #boss's weapon
     if weapon=="Mythril Sword": #your weapon (hopefully)
       return True #if you also have a mythril sword, you win
     else:
       return False #if you do not have a mythril sword, you lose.
   else:
     return True
 if "Mythril Sword" in inventory:
   weapon="Mythril Sword" #check to see if mythril sword is in inventory
 else:
   print("This is your inventory:",inventory) #show inventory
   weapon=input("What weapon do you want to use? (number, 0 is first item): ") #choose your weapon
 bossWeapon="Mythril Sword"
 fightWin=(boss(bossWeapon,weapon))
 if fightWin==True:
   print("You defeated the boss!") #if you won, say that you won.
   bossDefeated=True #set a boss defeated variable to true
   print("You have received a titanium bow!")
   inventory.append("titanium bow") #reward for winning
   print("Your new inventory:",inventory) #show inventory
 else:
   exit("You lost...") #if you lose, you die.
else:
  print("You decided to leave the boss alone.") #if you didn't want to fight, then leave it alone.
  bossDefeated=False #set a boss defeated variable to false

print()
print("Day 9\n") #day 9
if bossDefeated==True:
  print("After the boss battle, you feel thirsty and had to drink some water.")
  if "Bottle of freshwater" in inventory:
    inventory.remove("Bottle of freshwater") #drink the water
  else:
    print("You have no clean water to drink unfortunately.")
    hp-=75
    print("hp-75",hp) #dehydration
else:
  pass

print("You have found a radio on the ground and called through it for help.") #call for help
inventory.append("Radio") #give you the radio 
print("Your inventory",inventory) #show inventory
print()
if "titanium bow" in inventory:
  action=input("Would you like to tell the rescuers about your titanium bow? A: yes B: no ")
  if action.lower()=="a":
    print("You tell the rescuers about your titanium bow.")
  else:
    print("You chose not to tell them.")

print("Day 10\n") #day 10
print("After all this survivng, you are finally gonna get to leave this place in a few days.") #a normal print statement
print("You went to sleep, you have had a long 10 days.") #sleep

print()
print("Days 11-13\n") #days 11-13

print("You have been waiting for days alongside your radio, and have been making contact with the outside world and answering questions about your location and other things.") #a little bit of storyline
print()
if "Radio" and "Mythril Sword" in inventory: #check to see if mythril sword is in your inventory as well as the radio, so you can tell them about it.
  print("You told the rescuers you have a mytrhil sword, and you are more than willing to give it to them.")
else:
  pass

print()
action=input("Would you like to tell the rescuers about your adventures? a: yes b: no ")
if action.lower()=="a":
  print("You tell them about your adventures")
else:
  print("You chose to keep your secrets.")

print()
print("Day 14\n") #day 14 (final day)
print()

print("Finally, someone has arrived to help you out.")
if gender=="male": #if gender is male, make the rescuer say sir
  print("Sam: Hello Sir, you have been here for the past couple weeks, sorry about the long wait, but I'm here to bring you home now.")
elif gender=="female": #if gender is female, make the rescuer say ma'am
  print("Sam: Hello Ma'am, you have been here for the past couple weeks, sorry about the long wait, but I'm here to bring you home now.")
else: #if neither (somehow) make the rescuer say neither
  print("Sam: Hello, you have been here for the past couple weeks, sorry about the long wait, but I'm here to bring you home now.")

print("You survived!") #you win if you get here.
print("The end.") #says the end and ends the repl.
print()
print()
print("     /\     ")
print("    /  \   ")
print("   /    \  ")
print("  /      \ ")
print(" /        \ ")
print("/          \ ")    