import random as r
import time as t
def is_plural(word):
    plural_endings = ["s", "es", "ies", "ves", "ae", "i", "xes", "zes", "oes", "en", "le", "a"]
    
    # Check from longest to shortest ending to avoid false positives
    plural_endings.sort(key=len, reverse=True)
    
    for ending in plural_endings:
        if word.endswith(ending):
            return True
    return False

a=["Dangerous", "Beautiful", "Misleading", "Deceptive", "Helpful", "Useless", "Powerful", "Fragile", "Necessary", "Overwhelming", "Confusing", "Comforting", "Unpredictable", "Intoxicating", "Temporary", "Enduring", "Subjective", "Revolutionary", "Essential", "Misunderstood","A double-edged sword", "A matter of perspective", "Both a blessing and a curse", "More than it seems", "Hard to define", "A source of comfort", "A dangerous game", "Easier said than done", "The key to success", "The root of all problems", "A force of nature", "Difficult to control", "A test of patience", "The cause of suffering", "A reason to keep going", "A necessary evil", "A reflection of ourselves", "Impossible to ignore", "What you make of it", "A thing of the past", "a [SLUR]","a dingus","a trungle","just some bingle","a big brungus","a large dingle","a dungus","some random dangus","ballers","badass","a troglidite","a good thing","amazeballs","ballin","bad for the economy","a hellish mess","the skibidi rizzler","aids","meth","a gayahh [SLUR]","ligma","balls","dead","crappy","gassed","gas","hard","expensive","bedazzled","tired","back in town","joking"]
c=["can be","are","have","cannot be","must be","are straight up","will never be","has","is","be"]
d=["weed","zaza","fent","pure columbian","grandma","the boys","gays","you","i","math","chromebooks","women","men","your mom","rednecks","dogs","the news","my creator","gamers","batman","fatasses","spiderman","ethiopia","starving children","calculators","northern florida","stuff","'nam","words","children","human trafficing","white people","people of the colored variety","micheal jackson","nagging old ladies",    "the apple", "bananas", "the cherry", "dogs", "the cat", "elephants", "the tiger", "lions", "giraffes", "the zebra","cars", "the bicycle", "motorcycles", "the train", "airplanes", "the helicopter", "boats", "the submarine", "trucks", "buses","the house", "apartments", "the castle", "cabins", "the mansion", "huts", "the tent", "skyscrapers", "the barn", "lighthouses","the computer", "laptops", "the keyboard", "mice", "monitors", "printers", "the tablet", "smartphones", "headphones", "microphones",    "books", "the notebook", "pens", "the pencil", "erasers", "markers", "the chalk", "papers", "envelopes", "staplers",    "chairs", "tables", "the sofa", "beds", "pillows", "blankets", "dressers", "mirrors", "wardrobes", "lamps","oceans", "rivers", "the lake", "ponds", "the waterfall", "streams", "bays", "seas", "islands", "beaches",    "the sun", "moons", "stars", "planets", "galaxies", "the comet", "asteroids", "the black hole", "nebulae", "satellites","trees", "the bush", "flowers", "the grass", "vines", "cacti", "ferns", "the oak", "pines", "willows",    "hammers", "screwdrivers", "the wrench", "pliers", "saws", "drills", "chisels", "anvils", "nails", "screws","shirts", "pants", "jackets", "hats", "gloves", "scarves", "socks", "shoes", "boots", "belts",   "the pizza", "burgers", "the pasta", "soups", "salads", "the bread", "the cheese", "the butter", "yogurts", "the milk","violins", "pianos", "the guitar", "drums", "flutes", "trumpets", "saxophones", "cellos", "harps", "clarinets",    "diamonds", "the gold", "the silver", "bronzes", "rubies", "sapphires", "emeralds", "pearls", "opals", "topaz","doctors", "teachers", "engineers", "artists", "chefs", "the police", "firefighters", "farmers", "scientists", "pilots","mornings", "afternoons", "the evening", "nights", "the midnight", "the dawn", "dusks", "noons", "the twilight", "sunsets","the happiness", "the sadness", "the anger", "fears", "the love", "hopes", "the despair", "the courage", "curiosities", "the joy","football", "basketballs", "tennis", "soccer", "volleyballs", "hockey", "golf", "baseballs", "crickets", "rugby","knives", "forks", "spoons", "plates", "bowls", "cups", "mugs", "teapots", "kettles", "napkins","the rain", "the snow", "the hail", "the thunder", "the lightning", "the fog", "storms", "winds", "clouds", "the sunlight"
]
print(len(a) * len(c) * len(d))

while True:
  print("""


    ###                 ###
     +####           ####+ 
     000)             (000 
     000)    00000    (000 
      0)   000000000   (0  
          00000000000      """)
  b=r.choice(a)
  z=r.choice(c)
  e=r.choice(d)
  z=z.lower()
  e=e.lower()
  b=b.lower()
  if "are" in z:
      v = is_plural(e)
      if v == False:
          z = z.replace("are", "is")
  if "have" in z:
      v = is_plural(e)
      if v == False:
          z = z.replace("have", "has")
  print(" ")
  print(e+" "+z+" "+b)
  t.sleep(5)
  print("""



    ###                 ###
     +####           ####+ 
     000)             (000 
     000)    00000    (000 
      0)   00     00   (0  
          0        00
          """)
  t.sleep(r.randint(1,4))