import konstants as k

def handle_any(answer,) :
  return (answer != '')

def handle_yn(answer) :
  return ( answer == 'y' or answer == 'n' )

def handle_int(answer, bottom = 1, top = 15) :
  return answer.isdigit() and int(answer) >= bottom and int(answer) <= top
  
def handle_char(answer, allowed) :
  return (answer in allowed) and len(answer) == 1

def handle_str(answer, allowed) :
  return (answer in allowed)


# conversion of alphabet characters to number 
def chartonum(alpha) :
  return int(alpha, k.BASE)

def numtochar(num):
  if num < 10:
    return str(num)
  return chr(ord('A') + num - 10)

# generate possibilities for constrained sums
def keys_gen(places, total, minimum, maximum) :
  if places == 1 :
    if (total >= minimum) & (total <= maximum) :
      yield [total]
  else :
    for value in range(minimum, maximum + 1) :
      for perm in keys_gen(places - 1, total - value, minimum, maximum) :
        yield [value] + perm

