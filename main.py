from ai import call_gpt
import random
from graphics import Canvas
from strategies import oblique_strategies 
from strategies import creativity_quotes

#canvas dimensions
CANVAS_WIDTH = 600
CANVAS_HEIGHT = 300

#card dimensions
CARD_WIDTH = 475
CARD_HEIGHT = 150

#outline and text color lists
OUT_COLORS = ["coral", "dodgerblue", "limegreen", "fuchsia", "cyan"]
TXT_COLORS = ["royalblue", "blueviolet", "forestgreen", "orangered", "mediumturquoise"]

def main():
    
    """
    This program seeks to engage the user in an AI infused conversation thread and explain how it can help stimulate creativity. 
    It then generates a 'card' containing a randomly selected oblique strategy, sourced from a list of over 100 taken from Brian Eno's full deck.  
    I would like to draw the card with a rectangle and text that sits left-aligned above the centre line of each 'card'. 
    The colors of the text content and the rectangle's will be selected randomly from a limited palette each time the card is drawn. 
    Finally, after a card is randomly 'drawn' or generated, users will be offered text prompts to learn more about 'Oblique strategies' and aleatoricism.
    """

    creative_problem, name, yes_or_no = greeting()
    if yes_or_no != "yes":
        return
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT) 
    draw_card(canvas, creative_problem)
    learn_more(name)

# MILESTONE 1: Ask user to input their name
def greeting():
    print ("")
    print ("Hello! I'm Sven, the aleatoric robot. I'm here to help you generate new ideas and resolve creative problems.")
    print (" ")
    name = input("What's your name? ")
    print (" ")
    print ("Interesting!")
    print (" ") 
    response1 = call_gpt (f"Output a single sentence of no more than 25 words in which you say, 'The name {name}...' and then explain it's meaning")
    print (response1)
    print ("You probably knew that already, right? Pretty cool though.")
    print ("")
# MILESTONE 2: Ask user to input their creative problem or dilemma. Give an example in the prompt. N.B.  PONDERING WHETHER IT MIGHT BE BETTER NOT TO MAKE THEM INPUT HERE TO SPEED UP INTERACTION. 
    print (f"Okay {name}, let's talk creativity: 'creativity' describes our ability to generate ideas. We can apply new ideas to make something perform a new job or many new jobs. This process is called innovation. But sometimes we struggle to express our creativity. We lack inspiration and feel stuck.")
    print (" ")
    print ("It's natural! And I want to help." )
    print (" ")
    creative_problem = input ("Ok, in a few words, can you describe to me your creative problem? ")
    print (" ")
    print ("Thanks! Got it.")
    print (" ")
# MILESTONE 3: Address the user by name and ask if they would like to receive a creative strategt to help them rethink their problem. 
    yes_or_no = input(f"Let's see if we can solve this one together, {name}. Ok, so I'm going to draw a prompt card to consider a new approach to the problem. Ready to go? Write yes to proceed. ")
    yes_or_no_lower = yes_or_no.lower()
    if yes_or_no_lower != "yes":
        print (" ")
        print ("No worries. Thanks for playing. Come back again soon.")
    else:
        print (" ")
        print ("Awesome. We're going to break out of that block.")
        print (" ") 
    return creative_problem, name, yes_or_no_lower

# MILESTONE 4: Graphically represent the strategy as type on a card, and print the font in a random color. 
# This will also select and display an oblique strategy at random, along with a randomly selected creativity quote. 
    
def draw_card(canvas, creative_problem):
    # step one: draw the 'card' - an outline rectangle with randomly generated colors.
    #randomise outline and text colors 
    outline_color = random.choice(OUT_COLORS)
    text_color = random.choice(TXT_COLORS)
    #set coordinates for card outline
    x = 50 
    y = 75 
    width = x + CARD_WIDTH
    height = y + CARD_HEIGHT
    color = "white" 
    outline = random.choice(OUT_COLORS)
    canvas.create_rectangle (x, y, width, height, color, outline)

    # step two: write a line of text repeating the creative problem supplied by the user, above the 'card' outline
    # note that all text elements should aligned with the same x coordinates, secondary elements feature in black type, oblique strategy text in bold color
    user_text_x = x + CARD_WIDTH / 12
    user_text_y = 15
    font = "Futura"
    font_size = 9
    # I want to feature the 'creative_problem' variable and the text the user inputs into the line below. Would I use { } brackets like I would in a print f-string?
    text = "You wrote: "
    color = "black"
    canvas.create_text(user_text_x, user_text_y, text, font, font_size, color)

# step three: introduce the oblique strategy in a text line above the 'card outline' - maybe there is a simple way to combine this with step two? 
    problem_text_x = x + CARD_WIDTH / 12 
    problem_text_y = 35
    font = "Futura"
    font_size = 9
    color = random.choice(TXT_COLORS)   
    canvas.create_text(problem_text_x, problem_text_y, creative_problem, font, font_size, color)

    # step four: introduce the oblique strategy in a text line above the 'card outline' - maybe there is a simple way to combine this with step two? 
    intro_text_x = x + CARD_WIDTH / 12 
    intro_text_y = 55
    font = "Futura"
    font_size = 9
    text = "Okay. Try adopting this oblique strategy."
    color = "black"
    canvas.create_text(intro_text_x, intro_text_y, text, font, font_size, color)

    #step four: randomly generate the oblique strategy text and position above centre height in the card
    oblique_text_x = x + CARD_WIDTH / 12
    oblique_text_y = y + CARD_HEIGHT / 3 + 10 
    font = "Futura"
    font_size = 14
    text = random.choice (oblique_strategies)
    color = random.choice(TXT_COLORS)
    canvas.create_text(oblique_text_x, oblique_text_y, text, font, font_size, color)

    #step five: randomly select an inspiring creative quote and run uts text underneath the 'card' outline
    creativity_text_x = x + CARD_WIDTH / 12 
    creativity_text_y = y + CARD_HEIGHT + 15
    font = "Futura"
    font_size = 9
    # I'm unsure of how best to incorporate text line breaks with the longer quotes drawn rom the 'creativity_quotes' list in the 'strategies.py' file. 
    # An alternative approach might be to draw down creativity quotes from call-gpt and specify the permitted length for each line. I like my quotes though!
    text = random.choice (creativity_quotes)
    color = random.choice(TXT_COLORS)
    for line in text:
        canvas.create_text(creativity_text_x, creativity_text_y, line, font, font_size, color)
        creativity_text_y += 10

# MILESTONE 5: Supply a text prompt asking the user if they would like to learn more about oblique strategies. If yes, print a para of text. If no, restart the program.
# Not sure how best to manage the transition from the generated 'card' to this text prompt? 

def learn_more(name):    
    learn_more_answer = input(f"Hopefully this card will help, {name}! Would you like to learn more about OBLIQUE STRATEGIES? Write yes to proceed. ")
    learn_more_answer = learn_more_answer.lower()
    if learn_more_answer != "yes":
        print (" ")
        print ("No worries. Thanks for playing. Come back soon.")
        return None
    else:
        print (" ")
        print ("OBLIQUE STRATEGIES was a printed card set that was created in 1975 by the English songwriter and producer Brian Eno and artist Peter Schmidt.")
        print (" ")
        print ("Used throughout Eno’s production of David Bowie’s classic Berlin trilogy of albums ('Low', 'Heroes', and 'Lodger'), the tool has since been deployed by David Byrne, R.E.M. and Coldplay to enhance their creative process.")
        print (" ")
        print ("The OBLIQUE STRATEGIES card set is an 'aleatoric' tool: aleatoricism is the incorporation of chance and randomness in the creative process.")
        print (" ")
        print ("It encourages lateral thinking by offering unconventional prompts for creative dilemmas. Cards can help creators break through mental roadblocks by inviting them to approach their work from fresh, unexpected angles.") 
        print (" ")
        print ("Each card in the set contains a concise statement—ranging from direct suggestions to more abstract provocations. The goal is to challenge habitual thinking patterns and invite new possibilities into the creative process.")
        print (" ")
        print ("OBLIQUE STRATEGIES © 1975, 1978, and 1979 Brian Eno and Peter Schmidt")
        print (" ")
        second_learn_more_answer = input(f"Finally, I'm just a humble robot, {name}. But I have opinions! Would you like to know what my favourite oblique strategy is? Write yes to proceed. ")
        second_learn_more_answer = second_learn_more_answer.lower()
        if second_learn_more_answer != "yes":
            print (" ")
            print ("No worries, I'll keep them to myself! Thanks for reading. Reload this program to receive a fresh creative problem solving strategy.")
        else: 
            print (" ")
            print ("Awesome. Well, I was particularly struck by the aphorism, ‘Not building a wall but making a brick’.") 
            print (" ")
            print ("That's because this card succinctly describes the ‘decomposition’ problem solving process outlined by Professor Chris Piech in the second week of Code in Place.")
            print (" ")
            print ("Thanks Chris and Mehran. And thank you Matt Proxenos for checking my code! Reload this program to receive a fresh creative strategy.")
            print (" ")
    #not sure if there is a more elegant way to return the user to the beginning of the program?

if __name__ == "__main__":
    main()