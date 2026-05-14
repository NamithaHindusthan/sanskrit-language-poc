# -*- coding: utf-8 -*-

# Define functions with Sanskrit names
def कथय(sandesh):
  """This function prints a message. 'kathaya' means 'to say'."""
  print(sandesh)

def योग_करो(a, b):
  """This function adds two numbers. 'yoga_karo' means 'to do addition'."""
  return a + b

# --- Your main program ---
कथय("नमस्ते, विश्व!")  # Call the 'say' function

परिणाम = योग_करो(5, 3)  # Call the 'add' function
कथय("योगः अस्ति: " + str(परिणाम)) # Print the result