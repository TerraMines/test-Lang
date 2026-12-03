import codebase.tokenizer

def tests():
  invoke_test1 = """print("hallo", 1, 'x', True, 3.4, False);
  """
  codebase.tokenizer.Tokenizer().invoke_print_command(input=invoke_test1)


def main():
  print("hallo")
  tests()

if __name__ == "__main__":
  main()