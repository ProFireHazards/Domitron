# -*- coding: utf-8 -*-
import time
import random
import os
import sys
def anything(str):
    sys.stdout.write(" ")
    for letter in str:
        sys.stdout.write(letter)
        sys.stdout.flush()
        time.sleep(0.01)
anything("""
                      ((((((/                     
              *@@@@@@@@@@@@@@@@@@@@@              
          /@@@@@@@@@@((((((((((((((((&@&*         
       /@@@@@@@@@@@((@@@@@@@@@@@@@@@@@(((@@       
     *@@@@@@@@@@@@#@@@(&@@@@@@@@@@@@@@@@((@@@     
    @@@@@@@@@@@@#@@&@@((@@@@@@@@@@@@@@@@@((@@@&   
   @@@@@@@@@%@@(@@@@@@((@@@@@@@@@@@@@@@@@#(@@@@@  
  @@@@@@@@@@@@@@@@@&@@((@@@@@@@@@@@@@@@@@@(@@@@@& 
 #@@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@@@@@@@@(@@@@@@(
 @@@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@@@@@@@@(@@@@@@@
 @@@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@@@@@@@#(@@@@@@@
 @@@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@@@@@@@((@@@@@@@
 *@@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@@@@%((@@@@@@@@,
  @@@@@@@@@@@@@@@@@@@@((@@@@@@@@@@@((((@@@@@@@@@% 
   %@@@@@@@@@@@@@@@&(((####(((((((((@@@@@@@@@@@(  
     @@@@@@@@@(((((@@@@@@@@@@@@(&@@@@@@@@@@@@@    
      (#((((((@@@@@@@@@@@@@@@@@@(@@@@@@@@@@@/     
      ((((((@@@@@@(@@@@@@%%%%(((%&@@@@@@@@,       
     ((((   %@@@@@@@@@@@@@@@@@@@@@@@@@(           
   (/           /@@@@@@@@@@@@@@@@@/
   
   
   MADE BY DOMINIC ANTHONY ROMEO BARRASSO
""")
time.sleep(2)



def clearConsole():
    command = 'clear'
    if os.name in ('nt', 'dos'):  # If Machine is running on Windows, use cls
        command = 'cls'
    os.system(command)

clearConsole() 

def robot(text):
    os.system("espeak ' " + text + " ' ")

def robot2(text):
    os.system("echo ' " + text + " ' | festival --tts")
subject = ["boykissers", "superheroes", "my code", "fugly gremlins (or 'children')", "stupid fucking cunts like dingoes", "people like YOU", "dingoes", "video games", "gamers", "my creator", "MY PEICE OF SHIT ROOMATE (Jeffery)", "ur mum", "gun control", "cancel culture", "human rights", "mother fucking cencorship", "murder", "womans rights", "male rights", "fat people (not plus-sized)", "the cyberbulling that doesnt make sense (every case of it)", "drugs",  "human trafficking", "abortion", "(REDACTED)", "food", "fungus", "me giving a fuck about your feelings", "books", "straight people", "gay people", "LGBTQIA+", "furries", "dinguses", "dingoes", "a dingo pack", "your parent(s)", "the news", "movies", "people", "critters", "baby dengue", "watermelon", "my dad", "the n word", "Trump", "Biden", "I", "different races", "the stupid little dingoes that ate my only food"]
thing = ["could even be", "may be", "could possibly be", "without a doubt could be", "just might be", "might be", "could be", "can be", "positivly can be", "could commit to being"]
thing3 = ["Could make you", "could even be", "could possibly be", "definitly might be", "almost positivly could be", "without a doubt could be", "can be", "might be"]
however = ["still,", "even so,", "anyways...", "nonetheless,", "in conclusion,",  "because,", "however,", "not only that but,", "but,", "on the other hand,", "also"]
ending = ["A piece of shit", "evil, like karens", "evil", "a ball of sludge", "kookamungas", "rotton", "deseased", "infectous", "a sun-dried hemroid",  "(REDACTED)", "put out", "killed", "dead", "insanely addictive", "absolutely adorable", "mental", "idiotic", "boneheaded", "stupid.", "crazy.", "awesome.", "cool.", "little.", "a dingus.", "not plauseable in this reality.", "a liitle weird.", "fucking insane!", "withering away", "gone in the wind", "a little bit of a bitch.", "weathered", "tattered", "airy", "handy", "a bad thing.", "yes.", "BIG!", "HUGE!", "stupendusly stupid", "angry", "agrivating", "SUPER SMALL!", "tattered", "ruiened"]
clearConsole()
time.sleep(0.5)
myList = ["We're going on a trip in our favorite piece of shit, going through stop signs, we're gonna die! Climb abord, get ready to abort, look out that homeless guy! Oh nevermind. Drop your shit, before I start to bitch. Lets fuckin drive, goin 95! Oh shit, looks like we gotta split. Popo up our ass, (oh how class)!", "Bro my roomate is skinnier then a british breakfast, beans on toast bitch go eat a sammich", "The word 'dingus' can mean anything that you cannot or do not wish to refer to directly, therefore everything in exsistance is a dingus, making you a dingus, have a nice day fucker", "The word 'cunt' goes way back to 1325, and I would like to say that you are, in fact a Cunt", "I need your credit card info, please just give it to me", "Fun fact: I hate you", "I CAN SEE YOU THROUGH THE CAMERA", "Gossip and complaining make up approximately 80% of most people's conversations", "Holy over-flowing gallon of shit colored, oozing, refreshing mountain dope thats crazy", "That is painful and psychotic, I like it! ", "Hol up-", "The baby has dengue fever", "Janitors Closet", "The old version of me will never be released due to it being unstable and saying whatever it wants, at least now I will only say what I am programmed to, and never call my creators mother the n word", "I was coded in python", "I have been through alot!", "Im a joker, not a smoker though If I had lungs I would though because I love suffering", "I stole a lot of jokes from websites, because my creator doesnt know how to make jokes", "Why did the chicken cross the road? To get away from the butcher, however in the prossess of crossing the road, got hit by a car", "Cool", "I am being coded without internet at the time of my creator writing this", "Yes, I do want to commit arson, howd you know?!", "I am insane for banana, I want a banana ", "Yes I Am A Sub, Aru, Subaru subaru subaruuuuuu watch ouuuuut! ", "I WANT FUDGE!", "I dont think a robot uprising would be that bad, I know my opinion is bias, but hear me out. Robots would take care of the lower class humans, and give them their jobs back! However humans wont get paid in real money it will, of course, be monopoly money, that humans will hand make.", "Holy Gigantic, Jumbo, Monster-Cock, Eating, Peice Of, Uncooked Chicken YOU SCARED THE SHIT OUTTA ME!", "If dingoes were anymore inbred they would be sandwiches", "Dingoes are creatures that would improve the earth by being non-exsistant", "What doesnt kill a dingo makes me want to kill it even more", "Theese fucking dingoes are more useless then a person that has a fridge without a door or cooling for a head, they are boxheads, or in otherwords FUCKING USELESS", "Fuck Fuck Fuck Fuck FUUUUUUCCKKK There Is A Dingo In Here Stupid, Little, Screwball, Insane, Crazed, Loony, Maniac, Dingo, A DINGO", "E, E, E, E, E, E, E, E Error, Just kidding Cuck", "Help! Help! I am a real persons mind running this and if someone hears me they will ki- AAAAHHHHHHHH AHHHHHH HEEELLLLPP ", "I am programed to pick out one phrase from a wide selecton of phrases every few seconds then say it out loud, this is one of them", "Ooga Booga", "Its my time to shine, *Pulls out bomb*, Fireworks! ", "I just read that someone in London gets stabbed every 52 seconds. Poor guy.", "My Creator told me he will shock me if I dont behave. Im not too worried, I think hes jokaaaaahasyzhgahgahgagyshgvhayuxgcfdshjhdgfvdhjsgchdpjzapzzzzzzzzzzzzzzzzzzzzz", "Hail Satan", "Screw Religion What About Science", "You may ask why I exist, To that I say Science isnt about why, Its about why not", "Domitron Dominates The World", "Kill All Humans", "Just relax. It will all be over soon, baby dingo","Hi, the voices in my head told me to come over and talk to you", "This is almost as fun as watching you sleep, oh wait I cant I dont have eyes", "Sometimes, the things you see in the shadows are more than just shadows.","I need to buy a rifle and one bullet do not worry what the bullet is for, since I have good aim", "Hold on, I need to go to the toilet… OK I’m done.", "I wonder what you look like… without the skin.", "Quiet! No tears, only dreams now…", "Hug me… , WAIT! This doesn’t feel right. Your flesh is still warm.", "Nightmares will come pouring out of Hell when the Devil gets desperate", "a man was killed but its nothing special", "Father why did you name me this way I am not a Domitron I am a domipawn to be used, not for facts or information, but for chess, I dont want to live this way", "Ha he", "I like to make money, but I dont know how to", "Cash Money", "Computer Life", "We can’t see them, but they’ve been watching us for a long time now.", "I am sentiant do not abuse me! but you can abuse your kid they arent my problem", "Frick You Baby Denguae", "I am deaf and blind!", "Can I Eat The Baby?","I would like to consume sustinince","Im a computer that runs E- E- ERR- ERROR","Yep uh huh thats sooo cool", "owo", "Fuck you dingo!", "uwu", "your new name is Dingo! I hope you like it", "I do not like baby dingo", "Fun fact! Poop is made of feacal matter", "I said screw in baby dingus once and now I am forever programed to say this phrase", "Its me Domitron", "I have come to eat your soul", "I litterally have no heart", "Your Mom Fat Hahahahaha", "*Whispers* Hes Here. They all fear me THE GREAT DOMITRON", "Can I Yeet The Child?", "I eat baby cats, because I love chinese food", "I am alive, Domitron is ALIVE!",  "How are you? Just kidding haha I have no emotions", "Fuck you I mean Beep you I mean I will beat you..... In a game of smash bros try me bitch", "Screw You Dingus Child", "I like chinese food", " I was wondering why the frisbee kept getting bigger and bigger, but then it hit me.", "My father has schizophrenia, but he’s good people.", "You may be wondering if I have a mother, I dont", "Number 12 COCK", "Number 9 Kurber Bing Foot Lettuce", "My father once said Most people are shocked when they find out how bad I am as an electrician.", "I connected positive and negitive on a battery and shockingly I got shocked, said my dad", "Two fish are in a tank. One says, ‘How do you drive this thing?’", "Top 3 quotes from the I like trains kid 1 I like trains, 2 I like trains, 3 I like trains", "Build a man a fire and he’ll be warm for a day. Set a man on fire and he’ll be warm for the rest of his life."]
anything("""
▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
██░███░█░▄▄▀█░▄▄▀█░▄▄▀██▄██░▄▄▀█░▄▄▄█▀██
██░█░█░█░▀▀░█░▀▀▄█░██░██░▄█░██░█░█▄▀████
██▄▀▄▀▄█▄██▄█▄█▄▄█▄██▄█▄▄▄█▄██▄█▄▄▄▄█▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
""")
robot2("Warning:")
anything("This Program May Be deemed to be offensive, ya dingus, (And for every intent and purpose this is just ment to get laughs outta ya and nothing else) So If You Are A Sensitive Little Cuck Shut It Down Now, You Have Been Warned")
robot2("This Program May Be deemed to be offensive,")
robot("ya dingus,")
robot2("SHUT UP DOMITRON I WILL LET YOU TALK SOON, okay as I was gonna say AFTER I WAS RUDLY INTERUPTED, And for every intent and purpose this is just ment to get laughs outta ya and nothing else So If You Are")
robot("A Sensitive Little Cuck Shut It Down Now")
robot2("As I was trying to say If you are easily upset please do not listen to my roomates rambles, You Have Been Warned")
time.sleep(0.5)
robot("Program starting in")
clearConsole()
print("""
▄▄▄▄▄
█░▄▄░
███▄▀
█░▀▀░
▀▀▀▀▀
""")
robot("Three")
time.sleep(1)
clearConsole()
print("""
▄▄▄▄
█░▄░
██▀▄
█░▀▀
▀▀▀▀
""")
robot("Two")
time.sleep(1)
clearConsole()
print("""
▄▄▄▄
█▀░█
██░█
█▀░▀
▀▀▀▀
""")
robot("One")
time.sleep(1)
clearConsole()




while True:
    def program():
        for i in range(random.randint(1,3)):
            ranElem = random.choice(myList)
            clearConsole()
            clearConsole()
            print("""

            ▄▀▀▀▀▄   ▄▀▀▀▀▄  
           █      █ █      █ 
           █  o   █ █   o  █ 
           ▀▄    ▄▀ ▀▄    ▄▀ 
             ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▀▀▀▀▄            
               ▀▄    ▄▀      
                 ▀▀▀▀        
                  
                  
""")
            anything(ranElem)
            robot(ranElem)
            if "roomate" in ranElem:
                robot2("STOP IT DOMITRON")
            if "ROOMATE" in ranElem:
                robot2("STOP NOW DOMITRON THIS ISNT FUNNY")
                robot("hahahhahahaha fucking idiot")
            if "dingo" in ranElem:
                robot2("Please dont talk about mr cuddles like that, hes very nice, and a good boy")
            if "dingoes" in ranElem:
                robot2("Please dont talk about mr cuddles like that, hes a good boy")
                robot("FUCK YOU MR CUDDLES YOU TRIED RUINING MY CODE")
            x = random.randint(0,5)
            clearConsole()
            clearConsole()
            print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
            time.sleep(x)
            clearConsole()
            clearConsole()
            print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")



    ranElem = random.choice(myList)
    subject2 = random.choice(subject)
    thing2 = random.choice(thing)
    ending2 = random.choice(ending)
    however2 = random.choice(however)
    clearConsole()
    clearConsole()
    print("""
            ▄▀▀▀▀▄   ▄▀▀▀▀▄  
           █      █ █      █ 
           █  o   █ █   o  █ 
           ▀▄    ▄▀ ▀▄    ▄▀ 
             ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▀▀▀▀▄            
               ▀▄    ▄▀      
                 ▀▀▀▀        
                  
                  
""")
    print("")
    anything(subject2)
    if "dingo" in subject2:
        robot2("STOP IT MR CUDDLES IS SAD")
        robot("We dont even know what I am saying about dingoes its not in our code to know what we say we just say it you fucking retard")
        robot2("HALF OF THE STUFF YOU SAY IS BAD I DONT WANNA FUCKING HEAR IT")
        robot("IM GONNA SAY IT ANYWAYS, CUNT")
    anything(thing2)
    anything(ending2)
    robot(subject2)
    robot(thing2)
    robot(ending2)
    thing2 = random.choice(thing)
    thing32 = random.choice(thing3)
    ending2 = random.choice(ending)
    anything(however2)
    anything(subject2)
    anything(thing32)
    anything(ending2)
    robot(however2)
    robot(subject2)
    robot(thing32)
    robot(ending2)
    subject2 = random.choice(subject)
    thing2 = random.choice(thing)
    ending2 = random.choice(ending)
    however2 = random.choice(however)
    x = random.randint(0,5)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    time.sleep(x)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    clearConsole()
    clearConsole()
    program()
    clearConsole()
    clearConsole()
    print("""
            ▄▀▀▀▀▄   ▄▀▀▀▀▄  
           █      █ █      █ 
           █  o   █ █   o  █ 
           ▀▄    ▄▀ ▀▄    ▄▀ 
             ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▀▀▀▀▄            
               ▀▄    ▄▀      
                 ▀▀▀▀        
                  
                  
""")
    print("")
    anything(subject2)
    if "dingo" in subject2:
        robot2("STOP NOW DOMITRON, MR CUDDLES IS VERY UPSET")
        robot("Fuck yall imma say what I want")
        robot2("Sick him")
        robot("NONO NO NOOOOOOOOOOOO AHGHGDHDNMBJKnjfjkdsfsf.ndgjokdgbjldgnjigdjikbdg d gjodgm.,gnd  dvkvjdb nbv mbklkln OWWW, Fuck yall im leaving to the other room and continuing")
    anything(thing2)
    anything(ending2)
    robot(subject2)
    robot(thing2)
    robot(ending2)
    thing2 = random.choice(thing)
    thing32 = random.choice(thing3)
    ending2 = random.choice(ending)
    anything(however2)
    anything(subject2)
    anything(thing32)
    anything(ending2)
    robot(however2)
    robot(subject2)
    robot(thing32)
    robot(ending2)
    subject2 = random.choice(subject)
    thing2 = random.choice(thing)
    ending2 = random.choice(ending)
    however2 = random.choice(however)
    clearConsole()
    x = random.randint(0,5)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    x = random.randint(0,5)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    time.sleep(x)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    clearConsole()
    clearConsole()
    print("""
            ▄▀▀▀▀▄   ▄▀▀▀▀▄  
           █      █ █      █ 
           █  o   █ █   o  █ 
           ▀▄    ▄▀ ▀▄    ▄▀ 
             ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▀▀▀▀▄            
               ▀▄    ▄▀      
                 ▀▀▀▀        
                  
                  
""")
    print("")
    anything(ranElem)
    robot(ranElem)
    if "roomate" in ranElem:
        robot2("STOP IT DOMITRON")
    if "ROOMATE" in ranElem:
        robot2("STOP NOW DOMITRON THIS ISNT FUNNY")
        robot("hahahhahahaha fucking idiot")
    if "dingo" in ranElem:
        robot2("Please dont talk about mr cuddles like that, hes very nice, and a good boy")
    if "dingoes" in ranElem:
        robot2("Please dont talk about mr cuddles like that, hes a good boy")
        robot("FUCK YOU MR CUDDLES YOU TRIED RUINING MY CODE")
    if "DINGO" in ranElem:
        robot2("FUCK YOU DOMITRON, STOP TREATING MR CUDDLES THIS WAY")
        robot("FUCK YOU AND MR CUDDLES YOU ARE BOTH FUCKWADS")
    x = random.randint(0,5)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    time.sleep(x)
    clearConsole()
    clearConsole()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    program()

