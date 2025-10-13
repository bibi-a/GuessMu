#####################################

# FOL settings

N_MANY = 16        # number of formulae, options: 4, 8, 12, 16
MAX_DEPTH = 2      # max number of binary connectives in a formula, options: 0, 1, 2
CONNECTIVES = ['Negation', 'Conjunction', 'Disjunction', 'Conditional']
QUANTIFIERS = ['Universal', 'Existential']
FOL_PREDICATES = {'P': 1,
                  'Q': 1, 
                  'R': 2}
FOL_VARIABLES = ['x', 'y', 'z']
DOMAIN = {1, 2, 3}  # natural numbers only