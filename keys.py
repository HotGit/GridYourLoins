def keys(places, total) :
  result = [key for key in keys_gen(places, total) if len(set(key)) == len(key)]
  result = [key for key in result if max(key) < 10]
  return result

def keys_gen(places, total, minimum, maximum) :
  if places == 1 :
    if (total <= maximum) & (total >= minimum) :
      yield [total]
  else :
    for value in range(minimum, maximum + 1) :
      for perm in keys_gen(places - 1, total - value, minimum, maximum) :
        yield [value] + perm



print(len(list(keys_gen(7,31,1,9))))
