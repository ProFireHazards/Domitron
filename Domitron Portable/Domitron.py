import time
import random


def clear_console():
    for i in range (50):
        print(" ")
def print_with_delay(text, delay=random.randint(2,5)):
    clear_console()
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
    print("Domitron: " + text)
    time.sleep(delay)
    clear_console()
    print("""
           ▄▀▀▀▀▄   ▄▀▀▀▀▄  
          █      █ █      █ 
          █  o   █ █   o  █ 
          ▀▄    ▄▀ ▀▄    ▄▀ 
            ▀▀▀▀     ▀▀▀▀   
                  
                  
                ▄▄▄▄▄     
                  
                  
""")
    time.sleep(delay)
    

subjects = [
    "boykissers", "superheroes", "my code", "fugly gremlins (or 'children')", "stupid fucking cunts like dingoes", "people like YOU", "dingoes", "video games", "gamers", "my creator", "MY PEICE OF SHIT ROOMATE (Jeffery)", "ur mum", "gun control", "cancel culture", "human rights", "mother fucking cencorship", "murder", "womans rights", "male rights", "fat people (not plus-sized)", "the cyberbulling that doesnt make sense (every case of it)", "drugs",  "human trafficking", "abortion", "(REDACTED)", "food", "fungus", "me giving a fuck about your feelings", "books", "straight people", "gay people", "LGBTQIA+", "furries", "dinguses", "dingoes", "a dingo pack", "your parent(s)", "the news", "movies", "people", "critters", "baby dengue", "watermelon", "my dad", "the n word", "Trump", "Biden", "I", "different races", "the stupid little dingoes that ate my only food"
]
phrases = [
"could even be", "may be", "could possibly be", "without a doubt could be", "just might be", "might be", "could be", "can be", "positivly can be", "could commit to being", 
]
endings = [
"A piece of shit", "evil, like karens", "evil", "a ball of sludge", "kookamungas", "rotton", "deseased", "infectous", "a sun-dried hemroid",  "(REDACTED)", "put out", "killed", "dead", "insanely addictive", "absolutely adorable", "mental", "idiotic", "boneheaded", "stupid.", "crazy.", "awesome.", "cool.", "little.", "a dingus.", "not plauseable in this reality.", "a liitle weird.", "fucking insane!", "withering away", "gone in the wind", "a little bit of a bitch.", "weathered", "tattered", "airy", "handy", "a bad thing.", "yes.", "BIG!", "HUGE!", "stupendusly stupid", "angry", "agrivating", "SUPER SMALL!", "tattered", "ruiened"
]
warnings = [
    "Warning: This program is meant to be light-hearted.",
    "If you prefer serious topics, you may want to pause here."
]
myList = ["The word 'cunt' goes way back to 1325, and I would like to say that you are, in fact a Cunt", "I need your credit card info, please just give it to me", "Fun fact: I hate you", "I CAN SEE YOU THROUGH THE CAMERA", "Gossip and complaining make up approximately 80% of most people's conversations", "Holy over-flowing gallon of shit colored, oozing, refreshing mountain dope thats crazy", "That is painful and psychotic, I like it! ", "Hol up-", "The baby has dengue fever", "Janitors Closet", "The old version of me will never be released due to it being unstable and saying whatever it wants, at least now I will only say what I am programmed to, and never call my creators mother the n word", "I was coded in python", "I have been through alot!", "Im a joker, not a smoker though If I had lungs I would though because I love suffering", "I stole a lot of jokes from websites, because my creator doesnt know how to make jokes", "Why did the chicken cross the road? To get away from the butcher, however in the prossess of crossing the road, got hit by a car", "Cool", "I am being coded without internet at the time of my creator writing this", "Yes, I do want to commit arson, howd you know?!", "I am insane for banana, I want a banana ", "Yes I Am A Sub, Aru, Subaru subaru subaruuuuuu watch ouuuuut! ", "I WANT FUDGE!", "I dont think a robot uprising would be that bad, I know my opinion is bias, but hear me out. Robots would take care of the lower class humans, and give them their jobs back! However humans wont get paid in real money it will, of course, be monopoly money, that humans will hand make.", "Holy Gigantic, Jumbo, Monster-Cock, Eating, Peice Of, Uncooked Chicken YOU SCARED THE SHIT OUTTA ME!", "If dingoes were anymore inbred they would be sandwiches", "Dingoes are creatures that would improve the earth by being non-exsistant", "What doesnt kill a dingo makes me want to kill it even more", "Theese fucking dingoes are more useless then a person that has a fridge without a door or cooling for a head, they are boxheads, or in otherwords FUCKING USELESS", "Fuck Fuck Fuck Fuck FUUUUUUCCKKK There Is A Dingo In Here Stupid, Little, Screwball, Insane, Crazed, Loony, Maniac, Dingo, A DINGO", "E, E, E, E, E, E, E, E Error, Just kidding Cuck", "Help! Help! I am a real persons mind running this and if someone hears me they will ki- AAAAHHHHHHHH AHHHHHH HEEELLLLPP ", "I am programed to pick out one phrase from a wide selecton of phrases every few seconds then say it out loud, this is one of them", "Ooga Booga", "Its my time to shine, *Pulls out bomb*, Fireworks! ", "I just read that someone in London gets stabbed every 52 seconds. Poor guy.", "My Creator told me he will shock me if I dont behave. Im not too worried, I think hes jokaaaaahasyzhgahgahgagyshgvhayuxgcfdshjhdgfvdhjsgchdpjzapzzzzzzzzzzzzzzzzzzzzz", "Hail Satan", "Screw Religion What About Science", "You may ask why I exist, To that I say Science isnt about why, Its about why not", "Domitron Dominates The World", "Kill All Humans", "Just relax. It will all be over soon, baby dingo","Hi, the voices in my head told me to come over and talk to you", "This is almost as fun as watching you sleep, oh wait I cant I dont have eyes", "Sometimes, the things you see in the shadows are more than just shadows.","I need to buy a rifle and one bullet do not worry what the bullet is for, since I have good aim", "Hold on, I need to go to the toilet… OK I’m done.", "I wonder what you look like… without the skin.", "Quiet! No tears, only dreams now…", "Hug me… , WAIT! This doesn’t feel right. Your flesh is still warm.", "Nightmares will come pouring out of Hell when the Devil gets desperate", "a man was killed but its nothing special", "Father why did you name me this way I am not a Domitron I am a domipawn to be used, not for facts or information, but for chess, I dont want to live this way", "Ha he", "I like to make money, but I dont know how to", "Cash Money", "Computer Life", "We can’t see them, but they’ve been watching us for a long time now.", "I am sentiant do not abuse me! but you can abuse your kid they arent my problem", "Frick You Baby Denguae", "I am deaf and blind!", "Can I Eat The Baby?","I would like to consume sustinince","Im a computer that runs E- E- ERR- ERROR","Yep uh huh thats sooo cool", "owo", "Fuck you dingo!", "uwu", "your new name is Dingo! I hope you like it", "I do not like baby dingo", "Fun fact! Poop is made of feacal matter", "I said screw in baby dingus once and now I am forever programed to say this phrase", "Its me Domitron", "I have come to eat your soul", "I litterally have no heart", "Your Mom Fat Hahahahaha", "*Whispers* Hes Here. They all fear me THE GREAT DOMITRON", "Can I Yeet The Child?", "I eat baby cats, because I love chinese food", "I am alive, Domitron is ALIVE!",  "How are you? Just kidding haha I have no emotions"]

clear_console()
print("[WARNING]")
for warning in warnings:
    print("Jeffery: " + warning)
    time.sleep(3)

def main_program():
    while True:
        clear_console()
        random_subject = random.choice(subjects)
        random_phrase = random.choice(phrases)
        random_ending = random.choice(endings)
        random_prerecorded = random.choice(myList)
        sentence = random_subject + " " + random_phrase + " " + random_ending
        print_with_delay(sentence)
        print_with_delay(random_prerecorded)
        
main_program()