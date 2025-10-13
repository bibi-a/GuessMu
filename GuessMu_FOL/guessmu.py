import pygame 
import random
from gamestate import *
from buttons import CharacterButton
from inputbox import InputBox
from logbook import *
from hintbutton import *
from guessbutton import *
from gameovermenu import *
from FOLfml import *
from datetime import datetime
import os
import json
import time
from globalvariables import *
from settings import *


# Generating a legend for FOL version showing domain and predicates
def generate_legend(domain, predicates):
    
    legend = []
    
    # Display domain
    legend.append(f"Domain: {set(sorted(domain))}")
    
    # Display predicates
    pred_strings = []
    example_input = []
    for pred, arity in predicates.items():
        arguments = ",".join(["_"] * arity)
        pred_strings.append(f"{pred}({arguments})")
    
    legend.append("Predicates: " + ", ".join(pred_strings))

    # Display example user input (model format)
    examples = 0
    while examples < 5:
        pred, arity = random.choice(list(predicates.items()))
        arguments = [random.choice(list(domain)) for _ in range(arity)]
        if f"{pred}(" + ",".join(str(arg) for arg in arguments) + ")" not in example_input:
            example_input.append(f"{pred}(" + ",".join(str(arg) for arg in arguments) + ")")
            examples += 1 

    legend.append("Input a model in the following format: " + " ".join(sorted(example_input)))

    return legend


def main():
    """ Run the game: Guess Mu! """

    # game init

    pygame.init()

    # screen 

    screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
    pygame.display.set_caption('Guess Mu')


    # game state

    global_gamestate = GameState(N_MANY, MAX_DEPTH, FOL_VARIABLES, FOL_PREDICATES, DOMAIN, CONNECTIVES, QUANTIFIERS)

    # legend

    LEGEND_FONT = pygame.font.SysFont(LEGEND_TEXTFONT, LEGEND_FONTSIZE)
    legend_content = generate_legend(DOMAIN, FOL_PREDICATES)

    # inputbox

    INPUTBOX_FONT = pygame.font.SysFont(INPUTBOX_TEXTFONT, INPUTBOX_FONTSIZE)

    inputbox = InputBox(INPUTBOX_X, INPUTBOX_Y, INPUTBOX_WIDTH, INPUTBOX_HEIGHT, INPUTBOX_BACKGROUND, INPUTBOX_FRAMECOLOUR, INPUTBOX_FRAMESIZE, INPUTBOX_FONT, INPUTBOX_TEXTCOLOUR, INPUTBOX_INITIALTEXT, INPUTBOX_CURSORWIDTH, global_gamestate)

    # logbook 

    LOGBOOK_FONT = pygame.font.Font('DejaVuSans.ttf', LOGBOOK_FONTSIZE)

    logbook = LogBook(LOGBOOK_X, LOGBOOK_Y, LOGBOOK_WIDTH, LOGBOOK_HEIGHT, LOGBOOK_BACKGROUND, LOGBOOK_FRAMECOLOUR, LOGBOOK_FRAMESIZE, LOGBOOK_FONT, LOGBOOK_TEXTCOLOUR, global_gamestate)

    # hint button 

    HINTBUTTON_FONT = pygame.font.SysFont(HINT_BUTTON_TEXTFONT, HINT_BUTTON_FONTSIZE)

    hintbutton = HintButton(HINT_BUTTON_X, HINT_BUTTON_Y, HINT_BUTTON_WIDTH,HINT_BUTTON_HEIGHT, HINT_BUTTON_COLOUR, HINTBUTTON_FONT, HINT_BUTTON_TEXTCOLOUR, global_gamestate)

    # guess button 

    guessbutton = GuessButton(GUESS_BUTTON_X, GUESS_BUTTON_Y, GUESS_BUTTON_WIDTH, GUESS_BUTTON_HEIGHT, GUESS_BUTTON_COLOUR, global_gamestate)

    # gameover window 

    GAMEOVER_FONT = pygame.font.SysFont(GAMEOVER_TEXTFONT, GAMEOVER_FONTSIZE, bold = True)
    GAMEOVER_FONT_GO = pygame.font.SysFont(GAMEOVER_TEXTFONT_GO, GAMEOVER_FONTSIZE_GO, bold = True)

    gameover_window = GameOverMenu(GAMEOVER_WIDTH, GAMEOVER_HEIGHT, GAMEOVER_COLOURS, (GAMEOVER_FONT, GAMEOVER_FONT_GO), GAMEOVER_TEXTCOLOUR, global_gamestate)


    # buttons and panel configuration 

    BUTTON_FONT = pygame.font.Font('DejaVuSans.ttf', BUTTON_FONTSIZE)


    characterbuttons_list = []

    for i in range(ROWS):

        x_coordinate = PANEL_X

        if i == 0: 
            y_coordinate = PANEL_Y
        else: 
            y_coordinate = y_coordinate + BUTTON_HEIGHT + V_SPACE

        for j in range(COLUMNS): 

            index = COLUMNS * i + j

            character_button = CharacterButton(BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_COLOURS, BUTTON_FONT, BUTTON_TEXTCOLOUR, global_gamestate, index)
            
            character_button.rect.x = x_coordinate
            character_button.rect.y = y_coordinate
            character_button.text_center = character_button.name_surface.get_rect(center = character_button.rect.center)
            
            characterbuttons_list.append(character_button)

            x_coordinate = x_coordinate + BUTTON_WIDTH + H_SPACE


    # game loop

    FPS = 60
    clock = pygame.time.Clock()

    running = True

    start_time = time.time()

    while running: 

        event_list = pygame.event.get()

        for event in event_list:
            if event.type == pygame.QUIT:
                running = False 


        # clear the screen
        screen.fill(BACKGROUND_COLOUR)


        # create legend

        legend_surfaces = [LEGEND_FONT.render(line, True, LEGEND_TEXTCOLOUR) for line in legend_content]
    
        legend_rect = pygame.Rect(LEGEND_X, LEGEND_Y, LEGEND_WIDTH, LEGEND_HEIGHT)
        pygame.draw.rect(screen, LEGEND_BACKGROUND_COLOUR, legend_rect)

        for i, surf in enumerate(legend_surfaces):
            screen.blit(surf, (LEGEND_X + 30, LEGEND_Y + i * 25))
            
        # update events 

        for char in characterbuttons_list:
            char.update(event_list)

        inputbox.handle_event(event_list)
        inputbox.update()

        logbook.handle_event(event_list)
        logbook.update()

        hintbutton.update(event_list)
        guessbutton.update(event_list)

        gameover_window.handle_event(event_list)

        # draw on screen
        for char in characterbuttons_list:
            char.draw(screen)

        inputbox.draw(screen)
        logbook.draw(screen)
        hintbutton.draw(screen)
        guessbutton.draw(screen)
        gameover_window.draw(screen)

        # Update the screen with what we have drawn
        pygame.display.flip()
        
        # Limit to 60 frames per second
        clock.tick(FPS)



    # When the game is finished
    end_time = time.time()

    # Create game log with stats at the end of a game
    filename = input("Please enter a name for your game log file: ").strip()

    if not filename:
        filename = "game_log"
    if filename.endswith(".json"):
        filename -= ".json"

    timestamp = datetime.now().strftime("%d-%m-%Y_%H:%M")
    filename = f"{filename}_{timestamp}.json"

    base_dir = os.path.dirname(__file__)
    log_path = os.path.join(base_dir, "game_logs", filename)

    game_log = {
        # Settings
        "number_of_formulae": N_MANY,
        "max_binary_connectives_in_formulae": MAX_DEPTH,
        # Time
        "game_finished_on": timestamp,
        "total_game_duration": end_time - start_time,
        "number_of_questions_asked": len(logbook.oracle_answers),
        "average_thinking_time": (end_time - start_time) / len(logbook.oracle_answers) if logbook.oracle_answers else 0,
        # Mistakes
        "false_negative_mistakes": logbook.false_negatives,
        "false_positive_mistakes": logbook.false_positives,
        "total_hints_asked": hintbutton.hints_clicked,
        "wrong_final_guesses": guessbutton.wrong_final_guesses
    }

    with open(log_path, "w") as f:
        json.dump(game_log, f, indent=4)

    pygame.quit()


# Call the main function, start up the game
if __name__ == "__main__":
    main()