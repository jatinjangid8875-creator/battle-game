import random 
def use_potion():
    global hp 
    if hp>100: 
       hp = 100  
    hp = hp + random.randint(5,10)
    
name = input("What's your name? ")
hp = 100 

potions = 3 
print(name)
print(hp,"hp")

enemy_name = "MAJIN BOO" 
enemy_hp = 120 

print("enemy name -", enemy_name)
print(enemy_hp,"hp")

while hp> 0 and enemy_hp> 0: 
    print("   ") 
    print(name, "hp:",hp)
    print(enemy_name, "hp:",enemy_hp)
   
    choice = input("1)Attack 2)Use potion 3)Run:")
    attack =random.randint(25,30)
    enemy_attack =random.randint(15,30)
   
  

    if choice == "1": 
      enemy_hp = enemy_hp- attack 
      print(attack)
      hp = hp- enemy_attack 
      print(enemy_attack)
    elif choice == "2":
       if potions > 0: 
        use_potion()
        potions = potions - 1 
       else: 
        print("No potions left")
    elif choice =="3":
        print("You coward","come back")
        break 


print("Game Over")

if hp<=0:
        print("You died")
if hp>=0:     
        print("you won")

