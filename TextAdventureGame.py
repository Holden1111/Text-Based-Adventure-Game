import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pause(seconds):
    time.sleep(seconds)
    
os.system ("clear")

def intro():
    clear_screen()
    print("*******************************")
    print("       👻 Haunted House 👻      ")
    print("*******************************")
    print("""
    👻You are walking down and street and you 
    find yourself in front of a haunted house. 
    You walk up to the house and you see a old door creeked open.
    And a window at the side of the house!!!👻
    
    You have heard stories about this haunted house
    and if you go in the house you will be famous🎥!!!
    """)
    choice = input("Do you want to go in the 'door' or the 'window'?\n").lower()
    
    if choice == 'door':
        Foyer()
    elif choice == 'window':
        Dining_Room()
    else:
        print("❌Invalid choice. Try again.")
        pause(1)
        intro()

def Foyer():
    clear_screen()
    print("******************************")
    print("           🏚️Foyer🏚️          ")
    print("******************************")
    print("""
    You go inside the abandoned house into the Foyer, but 
    the door slams behind you🚪!!! and then you see a staircase 
    that looks dusty and worn out, but you also hear a 
    noise crying for help in the bathroom, but you aren't sure
    that noise was a human... or something else👻.
    """)
    choice2 = input("Do you want to go to the 'noise' or the 'staircase'?\n").lower()
    
    if choice2 == 'noise':
        print("\nAs you investigate the noise you step on a empty floorboard!!!")
        pause(4)
        print("💀Game Over!!! You fall 80 feet into a pit!!!🕳️\n")
        pause(4)
        play_again()
    elif choice2 == 'staircase':
        upstairs()
    else:
        print("❌Invalid choice. Try again.\n")
        pause(2)
        Foyer()
    

        
        
def upstairs():
    clear_screen()
    print("****************************")
    print("         🪜Upstairs🪜       ")
    print("****************************")
    print("""
    You walk up the creaky steps and you keep hearing crying,
    but instead of hearing it downstairs you hear it from the 
    master bedroom🛌. You start to wonder if there are people there
    and if you need to help them. But you also see in the corner 
    of your eye a table that has a mysterious glow which looks
    dangerous, but also at the same time it lures you closer 😵‍💫
    """)
    choice3 = input("Do you want to go and check out the crying in the 'bedroom', or check out the mysterious 'glow'?\n")
    
    if choice3 == 'bedroom':
        print("\n you walk into the bedroom you see a ghost and it lunges at you!!")
        pause(2)
        print("💀Game Over!!! The Ghost sucks your soul out of your body and leaves you there\n")
        pause(2)
        play_again()
    elif choice3 == 'glow':
        Win()
    else:
        print("❌Invalid choice, Try again.")
        upstairs()
        
        
def Win():
    clear_screen()
    print("*************************")
    print("       🥇You Win🥇       ")
    print("*************************")
    print("""
    As you walk up to the table as it is glowing
    you see the key to the door!!!. You can escape now!!! 
    """)
    choice4 =input("Congradulations you escaped the house!!! Do you want to play again? 'yes' 'no'").lower()
    
    if choice4 == 'yes':
        intro()
    elif choice4 == 'no':
        print("Thank you for playing my game!!!")
    else:
        print("❌Invalid choice, Try again.")
        Win()
        
def Dining_Room():
    clear_screen()
    print("***********************")
    print("     🍴Dining Room🍴   ")
    print("***********************")
    print("""
    As you enter into the dining room through the window
    it shuts behind you!!! You look around and you 
    see a creaky old stair case that you hear whispers
    from, and the basement where probably no good things
    have ever happened.🔪
    """)
    choice5 = input("Do you want to go 'upstairs', or into the 'basement'?\n").lower()
    
    if choice5 == 'upstairs':
        upstairs()
    elif choice5 == 'basement':
        basement()
    else:
        print("❌Invalid choice, Try again.")
        Dining_Room()
def basement():
    clear_screen()
    print("***********************")
    print("       ⬇Basement⬇    ")
    print("***********************")
    print("""
    You enter the basement and then you start to hear 
    noises coming from the dark!! You can go back
    upstairs or go investigate the noises.
    """)
    choice6 = input("Do you want to go look in the 'dark' or run back 'upstairs'?\n").lower()
    
    if choice6 == 'dark':
        Win2()
    elif choice6 == 'upstairs':
        print("\nAs you walk back up the stairs a ghost flys up to you and you fall!!!")
        pause(2)
        print("💀Game Over!!! A ghost spooked you and you fell.\n")
        pause(2)
        play_again()
    else:
        print("❌Invalid choice, Try again.")
        basement()
        

def Win2():
    clear_screen()
    print("***********************")
    print("      🥇You Win🥇      ")
    print("***********************")
    print("""
    As you walk up to invesigate the noise you see a 
    key on the ground!!! Now you can escape the
    haunted house!!!
    """)
    choice7 = input("Congradulations you have escaped the haunted house!!! Do you want to play again?: (yes/no)\n").lower()
    
    if choice7 == 'yes':
        intro()
    elif choice7 == 'no':
        print("Thank you so much for playing!!!\n")
    else:
        print("❌Invalid choice, Try again.")
        Win2()
    
    
def play_again():
    clear_screen()
    choice8 = input("\nDo you want to play again? (yes/no): \n")
    if choice8 == 'yes':
        intro()
    elif choice8 == 'no':
         print("\nThank you so much for playing!!!\n")
    else:
        print("❌Invalid choice, Try again.")
        play_again()
        

intro()