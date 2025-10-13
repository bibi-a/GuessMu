# GuessMu
### A first-order logic game in python

This project was done under the supervision of Balder ten Cate and Gregor Behnke at UvA, with the aim to extend a first version of gamified propositional logic education developed by Sara Rousta. Guess Mu is inspired by the classical <Guess Who?> board game; in our setting, the characters are formulas and the questions are truth interpretations. This extended version of the game specifically works with a fragment of first-order logic.


## How to get started

1. you will need to have Python 3 installed. Add the necessary additional packages (see requirements.txt).
2. download all the .py and .png files in this repository (save everything in the same folder).
3. in settings.py you can choose the type of game you want to play.

    #### Choose the number of formulas. Options are 4, 8, 12, 16:

        N_MANY = 16

    #### Choose the maximum number of binary connectives in a formula. Options are 0, 1, 2:
   
        MAX_DEPTH = 2

    #### Choose your logical operators. Options are 'Negation', 'Conjunction', 'Disjunction', 'Conditional':
   
        CONNECTIVES = ['Negation', 'Conjunction', 'Disjunction', 'Conditional']

    #### Choose your quantifiers. At least one must be included. Options are 'Universal', 'Existential':
   
        QUANTIFIERS = ['Universal', 'Existential']

    #### Choose your predicate constants and their respective arity (degree of n terms they are followed by). 
       
        FOL_PREDICATES = {'P': 1, 
                          'Q': 1,
                          'R': 2}

    #### Choose your individual variables.
       
        FOL_VARIABLES = ['x', 'y', 'z']

    #### Choose your domain. Its objects may only be natural numbers.
        
        DOMAIN = {1, 2, 3}


   Warning: the options above are not completely independent. If you, for example, define too few predicates and include too few logical operators or quantifiers, it may happen that no 16 logically inequivalent formulae can be generated for the game. This may cause the game to crash, i.e, for the screen to stay black.
  
5. finally, you can run the game from guessmu.py.


## Game instructions 

1. ###  How to ask questions

You ask questions by formulating an interpretation. In the inputbox, enter predicates of degree n instantiated with n objects from the domain (between parentheses) that are all true in the interpretation. The rest (everything not specifically inputted) is assumed to be false in the interpretation. 
For example, given FOL_VARIABLES and DOMAIN as above, we have that the input

    P(1) R(3,1) R(2,2)

corresponds to the following interpretation I = (D,V) where

    D = {1, 2, 3} and V(P) = {1}, V(Q) = {}, and V(R) = {(3,1), (2,2)}.

The game then answers by saying whether this specified interpretation makes the mystery formula mu true or not. 

2. ### How to deactivate/reactivate a character

After having received an answer to your question, you can eliminate characters that do not align with the answer. Active characters have a light blue colour and can be eliminated (deactivated) by clicking on them, turning them a dark grey colour. Eliminated characters can be reactivated by clicking on them again. 

3. ### How to remember the questions you have asked

Whenever you ask a question, the oracle's answer will be saved in the logbook. By clicking on the arrows you can scroll through your previous questions and answers. Note that when you ask a question you have already asked previously, the logbook does not output the response a second time.  

4. ### How to get a hint

Click and hold on the hint button to see which characters can be eliminated according to the last oracle answer (of your most recent asked question). 

5. ### Guess Mu!

When all the characters but one have been deactivated, click on the guess button. 

6. ### Game Over 

The result of your guess will be shown on the screen. Follow the instructions. When you restart, the game will be exactly the same as before (even the secret character). See if you can finish the game in fewer steps, or why not challenge a friend to do that?!

To run a new game, close the window and rerun the program. 

7. ### Game logs

When you close the game window, the terminal asks you to input a name for a .json file that has recorded in-game evaluations and information such as game duration (in seconds), number of hints asked, and number of mistakes made. This file is then saved automatically in the game_logs folder, in the main folder GuessMu_FOL. 

### Have fun!