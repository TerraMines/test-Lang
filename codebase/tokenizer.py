from enum import Enum
import re

class TokenType(Enum):
  DEFAULT = 1000
  PRINT_COMMAND = 0
  VARIABLE_COMMAND = 1
  IF_COMMAND = 2
  ELSE_COMMAND = 3 
  FOR_LOOP_COMMAND = 4
  EOF_COMMAND = 5
  NUMBER = 6
  FLOAT = 7
  STRING = 8
  BOOL = 9
  CHAR = 10

class Tokenizer:
  line_number = 0
  command_type = TokenType.DEFAULT # we set the default program as this
  command_token_list = []
  token_list = []
  map_id_to_token_in_respective_order = {}

  """
  this command is used to invoke basic syntax printing 
  this command is variadic
  print();
  """
  def invoke_print_command(self, input):
    for character in input:
      if character.rfind("print"):
        self.token_list.append(TokenType.PRINT_COMMAND)
        self.map_id_to_token_in_respective_order["print"] = TokenType.PRINT_COMMAND
        break

    for character in input:
      ch = character.rfind("True") | character.rfind("False")
      self.token_list.append(TokenType.BOOL)
      if ch:
        get_bool_atom = ch == -1
        self.map_id_to_token_in_respective_order[get_bool_atom] = TokenType.BOOL
        break

    match_string = re.findall(r'"[^"]*"', input)
    if match_string:
      self.token_list.append(TokenType.STRING)

    match_char = re.findall(r"'[^']*'", input)
    if match_char:
      self.token_list.append(TokenType.CHAR)

    match_number = re.findall(r"\d+", input)
    if match_number:
      self.token_list.append(TokenType.NUMBER)

    match_float = re.findall(r"\d+\.\d+", input)
    if match_float:
      self.token_list.append(TokenType.FLOAT)

    self.command_token_list.append(self.token_list)
    print(self.token_list)
    print(self.map_id_to_token_in_respective_order)