from random import randint
import numpy as np
from itertools import product
import random
from collections import defaultdict
from settings import *

# DEFINING THE FOL GRAMMAR

# CONNECTIVES

class Predicate:
    def __init__(self, symbol, args):
        self.symbol = symbol
        self.args = args
    def __str__(self):
        return f"{self.symbol}({', '.join(self.args)})"
    def __repr__(self):
        return self.__str__()

class Negation:
    def __init__(self, sub):
        self.sub = sub
    def __str__(self):
        # Cases where negation doesn't need to be followed by parentheses
        if isinstance(self.sub, Negation) or isinstance(self.sub, Predicate):
          return f"¬{self.sub}"
        # With parentheses
        else: 
          return f"¬({self.sub})"

class Conjunction:
    def __init__(self, left, right):
        self.subs = (left, right)
    def __str__(self):
        return f"({self.subs[0]} ∧ {self.subs[1]})"

class Disjunction:
    def __init__(self, left, right):
        self.subs = (left, right)
    def __str__(self):
        return f"({self.subs[0]} ∨ {self.subs[1]})"

class Conditional:
    def __init__(self, left, right):
        self.subs = (left, right)
    def __str__(self):
        return f"({self.subs[0]} → {self.subs[1]})"

# QUANTIFIERS

class Universal:
    def __init__(self, variable, sub):
        self.variable = variable
        self.sub = sub
    def __str__(self):
        return f"∀{self.variable}{self.sub}"

class Existential:
    def __init__(self, variable, sub):
        self.variable = variable
        self.sub = sub 
    def __str__(self):
        return f"∃{self.variable}{self.sub}"
    


# FUNCTIONS

# RANDOM FOL FORMULA GENERATOR
def inner_formula(pred, used_vars, fol_variables, connectives, quantifiers, predicates, depth):

  local_used_vars_og = set(used_vars.copy())
  local_used_vars_dyn = set(used_vars.copy())

  # "Base case" inner formula
  sub1 = Predicate(pred, used_vars)

  if depth == 0:
    # No binary connectives, but possibly a single negation
    if 'Negation' in connectives:
      odds = random.randint(0, 1)
      if odds == 1:
        return Negation(sub1)
      else: 
        return sub1
    else:
      return sub1

  else: 
    # One or two binary connectives
    connective = random.choice(connectives)
   
    if connective == 'Negation':
      # Still allow the possibility (50%) of an additional binary connective or double negation
      odds = random.randint(0, 1)
      if odds == 0:
        return Negation(sub1)
      else: 
        sub1 = Negation(sub1)
   
    connective = random.choice(connectives)
    
    if connective == 'Negation':
      if depth == 1:
        return Negation(sub1)
      else: # if depth == 2
        sub1 = Negation(sub1)
    
    else:
        # Introduce new predicate for the binary connective
        pred2 = random.choice(list(predicates.keys()))
        vars2 = random.choices(fol_variables, k=predicates[pred2])
        sub2 = Predicate(pred2, vars2)

        # For all vars in vars2, check whether it is in used_vars
        for var in vars2:
          if var not in local_used_vars_dyn:
            # Otherwise, introduce new quantifiers to bind the new variables to avoid free variables
            quantifier = random.choice(quantifiers)
            
            if quantifier == 'Universal':
              sub2 = Universal(var, sub2)
            if quantifier == 'Existential':
              sub2 = Existential(var, sub2)
            
            local_used_vars_dyn.add(var)

        if connective == "Conjunction":
          if depth == 1:
            return Conjunction(sub1, sub2)
          else:
            sub1 = Conjunction(sub1, sub2)

        elif connective == "Disjunction":
          if depth == 1:
            return Disjunction(sub1, sub2)
          else:
            sub1 = Disjunction(sub1, sub2)

        elif connective == "Conditional":
          if depth == 1:
            return Conditional(sub1, sub2)
          else:
            sub1 = Conditional(sub1, sub2)
    
    # Two binary connectives
    connective = random.choice(connectives)
    
    if connective == 'Negation':
      return Negation(sub1)
    
    else:
        # Introduce new predicate for the second binary connective
        pred2 = random.choice(list(predicates.keys()))
        vars2 = random.choices(fol_variables, k=predicates[pred2])
        sub2 = Predicate(pred2, vars2)

        # For all vars in vars2, check whether they are bound directly preceding the binary operation
        for var in vars2:
          if var not in local_used_vars_dyn or var not in local_used_vars_og: 
            # Otherwise, introduce new quantifiers to bind the new variables to avoid free variables
            quantifier = random.choice(quantifiers)
            
            if quantifier == 'Universal':
              sub2 = Universal(var, sub2)
            if quantifier == 'Existential':
              sub2 = Existential(var, sub2)
            
            local_used_vars_dyn.add(var)

        if connective == "Conjunction":
          return Conjunction(sub1, sub2)

        elif connective == "Disjunction":
          return Disjunction(sub1, sub2)

        elif connective == "Conditional":
          return Conditional(sub1, sub2)


def outer_formula(fol_variables, connectives, quantifiers, predicates, max_depth):
  """
  Makes sure a random FOL formula starts with at least one quantifier, based on the predicate it selects.

  Parameters:

    fol_variables: list of variables to choose from
    quantifiers: list of quantifiers to choose from (Universal, Existential, or both)
    predicates: dictionary containing FOL predicates and their arities

  Returns: the start of a FOL formula.
  """
  depth = random.randint(0, max_depth) # To make sure formulas of any length (also shorter than the max_depth) can be generated 

  pred = random.choice(list(predicates.keys()))
  arity = predicates[pred] # At this point the maximum arity is 2
  used_vars = random.choices(fol_variables, k=arity)
  quantifier = random.choice(quantifiers)

  if len(set(used_vars)) == 2: # If a predicate with arity 2 uses two different variables
    quantifier2 = random.choice(quantifiers) # An extra quantifier is needed
    var1 = used_vars[0]
    var2 = used_vars[1]

    sub = inner_formula(pred, used_vars, fol_variables, connectives, quantifiers, predicates, depth)

    if quantifier == 'Universal':

      if quantifier2 == 'Universal':
        sub2 = Universal(var2, sub)
        return Universal(var1, sub2) 

      elif quantifier2 == 'Existential':
        sub2 = Existential(var2, sub)
        return Universal(var1, sub2)
        
    elif quantifier == 'Existential':

      if quantifier2 == 'Universal':
        sub2 = Universal(var2, sub)
        return Existential(var1, sub2)
          
      elif quantifier2 == 'Existential':
        sub2 = Existential(var2, sub)
        return Existential(var1, sub2)
  
  elif len(set(used_vars)) == 1: # If the arity is 1 or the predicate uses the same variable twice
    if quantifier == 'Universal':
      return Universal(used_vars[0], inner_formula(pred, used_vars, fol_variables, connectives, quantifiers, predicates, depth))
    
    elif quantifier == 'Existential': 
      return Existential(used_vars[0], inner_formula(pred, used_vars, fol_variables, connectives, quantifiers, predicates, depth))
  
  else: # Other cases, but should not be possible (perhaps later create option for arity 3)
    return None


# RANDOM FOL MODEL GENERATOR
def random_model_generator(domain, predicates):
  """Generates a random FOL model, given a domain of natural numbers and a
     set of predicates and their respective arities.

  Parameters:

    domain: a set with natural numbers.
    predicates: a dictionary with the FOL predicates used in the formulas (and their arities).

  Returns: a model for first-order logic.
  """

  model = {}

  for predicate in predicates:

    if predicates[predicate] == 1: # When the arity of the predicate is 1
      unused_domain = list(domain)
      interpretation = set()
      size = random.randint(0, len(domain)) # may be zero, i.e. 'P' = {}

      for _ in range(size):
        picked_number = random.choice(unused_domain) # randomly pick number from the domain
        unused_domain.remove(picked_number) # remove picked number from unused domain
        interpretation.add(picked_number) # add 'number' to the set of that predicate

      model[predicate] = interpretation

    else: # When the arity of the predicate is 2
      unused_domain_tuples = [(x, y) for x in list(domain) for y in list(domain)]
      interpretation = set()
      size = random.randint(0, len(unused_domain_tuples))

      for _ in range(size):
        picked_tuple = random.choice(unused_domain_tuples) # randomly pick tuple from the domain
        unused_domain_tuples.remove(picked_tuple) # remove picked tuple from unused domain
        interpretation.add(picked_tuple) # add 'number' to the set of that predicate

      model[predicate] = interpretation

  return model


# FOL FORMULA EVALUATOR
def fml_evaluator(formula, model, assignment={}, domain=DOMAIN):
    if isinstance(formula, Predicate):
        pred_interpretation = model.get(formula.symbol, set()) # the set of numbers from the domain that are true in the predicate
        args = tuple(assignment[arg] for arg in formula.args) # for predicates with an arity of 2 or more (tuples)
        
        if len(args) == 1 and all(isinstance(e, int) for e in pred_interpretation): # for predicates with an arity of one
          return args[0] in pred_interpretation

        return args in pred_interpretation

    elif isinstance(formula, Negation):
        return not fml_evaluator(formula.sub, model, assignment, domain)

    elif isinstance(formula, Conjunction):
        return fml_evaluator(formula.subs[0], model, assignment, domain) and \
               fml_evaluator(formula.subs[1], model, assignment, domain)

    elif isinstance(formula, Disjunction):
        return fml_evaluator(formula.subs[0], model, assignment, domain) or \
               fml_evaluator(formula.subs[1], model, assignment, domain)

    elif isinstance(formula, Conditional):
        antecedent = fml_evaluator(formula.subs[0], model, assignment, domain)
        consequent = fml_evaluator(formula.subs[1], model, assignment, domain)
        return (not antecedent) or consequent

    elif isinstance(formula, Universal):
        var = formula.variable
        return all(fml_evaluator(formula.sub, model, {**assignment, var: val}, domain) for val in domain)
    
    elif isinstance(formula, Existential):
        var = formula.variable
        return any(fml_evaluator(formula.sub, model, {**assignment, var: val}, domain) for val in domain)

    else:
        raise ValueError(f"Unknown formula type: {formula}")


# CREATING CHARACTERS (FORMULAE) FOR THE GAME
def random_n_FOLfml(n, domain, predicates, fol_variables, connectives, quantifiers, max_depth):
  models = []
  while len(models) < 10:
    new_model = random_model_generator(domain, predicates)
    if new_model not in models:
      models.append(new_model)

  # Creating the "truthtable", i.e., checking non-equivalence
  total_eval = []
  fol_formulas = []

  while len(total_eval) < n: # Keep going until you have n non-equivalent FOL formulas
    eval_row = []
    formula = outer_formula(fol_variables, connectives, quantifiers, predicates, max_depth)
    
    for model in models:
      eval_row.append(fml_evaluator(formula, model, {}, domain))
    
    if eval_row not in total_eval:
      total_eval.append(eval_row)
      fol_formulas.append(formula)

  return fol_formulas

