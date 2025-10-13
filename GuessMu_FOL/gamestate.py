from propfml import *
from FOLfml import *
import random
import ast
from settings import *


class Character(): 

    def __init__(self, fml):
        
        self.name = fml
        self.alive = True


class GameState(): 

    def __init__(self, n_many, max_depth, fol_vars, predicates, domain, connectives, quantifiers):

        # make the formulas
        
        self.n_many = n_many 
        self.domain = domain
        self.predicates = predicates
        self.max_depth = max_depth
        self.fol_vars = fol_vars
        self.connectives = connectives
        self.quantifiers = quantifiers

        self.fml_list = random_n_FOLfml(self.n_many, self.domain, self.predicates, self.fol_vars, self.connectives, self.quantifiers, self.max_depth)

        self.characters_list = [Character(formula) for formula in self.fml_list]
        
        self.main_character_index = random.randint(0, self.n_many - 1)
        self.main_character = self.characters_list[self.main_character_index]

        # processing queries 
        
        self.query_list = []
        self.answer_list = []
        self.question_already_asked = False
        self.valid_query = True

        # flag for processing hint
        self.hint_asked = False

        # flag for restarting the game
        self.game_over = False

    
    def process_user_input(self, user_input, predicates, domain):
    
        # input of the form: P(1) P(2) R(1,1) R(0,2)

        self.valid_query = True
        self.question_already_asked = False

        # Start with empty sets for all predicates
        model = {pred: set() for pred in predicates}     
        
        # Split on whitespace, then on '('
        for token in user_input.split():
            # If wrong input format is used, error
            if '(' and ')' not in token:
                self.valid_query = False
                break
            
            pred, objects = token.split('(')
            objects = objects.replace(')', '')
            # If the predicate in user input does not exist, error
            if pred not in predicates:
                self.valid_query = False
                break
            
            arity = predicates[pred]
            args = objects.split(',')

            # If the number of args does not match the predicate's arity, error
            if len(args) != arity:
                self.valid_query = False 
                break
            
            # If an object in user input does not exist in domain, error
            if any(int(arg) not in domain for arg in args):
                self.valid_query = False
                break
            

            entry = int(args[0]) if arity == 1 else tuple(int(arg) for arg in args)
            model[pred].add(entry)
        
        if not self.valid_query:
            return
        
        else:
            # Check that the same model has not been inputted before
            if model not in self.query_list:
                curr_answer = fml_evaluator(self.main_character.name, model, {}, domain) #returns True or False

                self.answer_list.append(curr_answer)
                self.query_list.append(model)
    
            else:
                self.question_already_asked = True
            
            return
        
    
    


    def process_hint(self, characterindex):
        character = self.characters_list[characterindex]

        if len(self.query_list) > 0:
            if character.alive:
                if fml_evaluator(character.name, self.query_list[-1], assignment={}, domain=DOMAIN) != self.answer_list[-1]:
                    return True
                else:
                    return False
            else:
                return False
        else: 
            return False


    def kill_character_helper(self):

        kill_characters_list = []

        if len(self.query_list) > 0: 
            for character in self.characters_list:
                    if character.alive:
                        if fml_evaluator(character.name, self.query_list[-1], assignment={}, domain=DOMAIN) != self.answer_list[-1]:
                            kill_characters_list.append(character)
                    else: 
                        continue

        return kill_characters_list
    
    def life_toll(self):
        alive = 0 
        for char in self.characters_list:
            if char.alive:
                alive += 1
            else:
                continue 
        
        return alive
    
    def guessed_right(self):
        
        if self.game_over:
            for i, char in enumerate(self.characters_list):
                if char.alive and i == self.main_character_index:
                    return True
                elif char.alive and i != self.main_character_index:
                    return False
                else: 
                    continue

    def restart_game(self):
                
        self.query_list = []
        self.answer_list = []
        self.question_already_asked = False
        self.valid_query = True

        self.hint_asked = False

        self.game_over = False

        for char in self.characters_list:
            char.alive = True


    def return_to_game(self):

        self.game_over = False








        