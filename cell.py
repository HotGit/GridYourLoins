from enum import Enum
import math
import konstants as k


# class CellStatus(Enum) :
#   VIRGIN = 0
#   VOID = 1
#   SOLVED = 2
#   UNSOLVED = 3
#   UNKNOWN = 4
#   SET = 5
#   GUESSED = 6
#   PENCILLED = 7
#   ERROR = 8

class CellStatus(Enum) :
  VIRGIN = 0
  VOID = 1
  ENTERED = 2
  PENCILLED = 3

# class MetaFlavour(Enum) :
#   NOT_META = 0
#   VOID = 1
#   KAKURO = 2
#   SKYSCRAPER = 3
#   OUTSIDE = 4 # Forgot what this one was 
#   PICROSS = 5

class MineFlavour(Enum) :
  EVEN = 0
  ODD = 1
  HIGH = 2
  LOW = 3

class Cell:
  def __init__(self, index):
  # def __init__(self, index, size, row_count, t_frame, b_frame, col_count, l_frame, r_frame, constraints, alphabet):
    
    self.index = index
    # self.constraints = constraints[:]  # unique box constraint will highlight boxes below

    # # locus
    # self.row = math.floor( index / col_count) + 1
    # self.col = (index % col_count) + 1
    # self.x = k.PUZZLE_X + k.THIN_LINE + (index % col_count) * (size + k.THIN_LINE)
    # self.y = k.PUZZLE_Y + k.THIN_LINE + math.floor( index / col_count) * (size + k.THIN_LINE)
    # if t_frame > 0 :
    #   if self.row > t_frame :
    #     self.x += k.FAT_LINE
    #   if self.row > (row_count - b_frame) :
    #     self.x += k.FAT_LINE
    # if l_frame > 0 :
    #   if self.col > l_frame :
    #     self.y += k.FAT_LINE
    #   if self.col > (col_count - r_frame) :
    #     self.y += k.FAT_LINE
    # if "Unique Box Constraint" in self.constraints :
    #   self.x += k.FAT_LINE * (1 + math.floor((index % col_count) / math.sqrt(col_count)))
    #   self.y += k.FAT_LINE * (1 + math.floor(index / col_count / math.sqrt(col_count)))
    # self.centre_x = self.x + math.floor(size / 2)
    # self.centre_y = self.y + math.floor(size / 2)

    
    # self.alphabet = alphabet[:]

    # # game state
    # self.status = CellStatus.VIRGIN
    # self.tag = None
    # self.marks = []
    # self.entry = None
    # self.entry_mut = True
    # self.pencils = []
    # self.corner_pencils = []
    
    # self.allowed = None
    # self.forbidden = None
    # self.reset_allow_forbid()
    
    # # cell state
    # self.hover = False # Am I on cell?
    # self.chosen  = False # Have I chosen cell?
    # self.error = False # Refree has called foul on this cell
    # self.highlight = False # Hinting this cell
    # self.fog = False
     
    # # neighbours
    # self.NEWS_neighbours = [None] * 4 # N,E,S,W
    # if self.index - col_count >= 0 :
    #   self.NEWS_neighbours[0] = self.index - col_count
    # if (self.index + 1) % col_count != 0 :
    #   self.NEWS_neighbours[1] = self.index + 1
    # if self.index + col_count < col_count * row_count :
    #   self.NEWS_neighbours[2] = self.index + col_count  
    # if self.index % col_count != 0 :
    #   self.NEWS_neighbours[3] = self.index - 1
    # # self.NEWS_neighbours.sort() # Do I want to sort these? THink maybe not .... 

    # self.x_neighbours = [None] * 4 # NE, SE, SW, NW
    # if self.index - col_count >= 0 and (self.index + 1) % col_count != 0 :
    #   self.x_neighbours[0] = self.index - col_count + 1
    # if self.index + col_count < col_count * row_count and (self.index + 1) % col_count != 0 :  
    #   self.x_neighbours[1] = self.index + col_count + 1
    # if self.index + col_count < col_count * row_count and self.index % col_count != 0 :  
    #   self.x_neighbours[2] = self.index + col_count - 1
    # if self.index - col_count >= 0 and self.index % col_count != 0 : 
    #   self.x_neighbours[3] = self.index - col_count - 1 
    # # self.x_neighbours.sort()

    # self.nearest_neighbours = []
    # for i in range(4) :
    #   self.nearest_neighbours.append(self.NEWS_neighbours[i])
    #   self.nearest_neighbours.append(self.x_neighbours[i])
    # self.nearest_neighbours = [x for x in self.nearest_neighbours if x is not None]
    # self.nearest_neighbours.sort()

    # self.col_neighbours = []
    # for i in range(self.index % col_count, col_count * row_count, col_count) :
    #   if i != self.index :
    #     self.col_neighbours.append(i)

    # self.row_neighbours = []
    # for i in range(math.floor(self.index / col_count) * col_count, (math.floor(self.index / col_count) + 1) * col_count ) :
    #   if i != self.index :
    #     self.row_neighbours.append(i)
    
    # self.box_neighbours = []
    # if row_count == col_count and (math.floor(math.sqrt(col_count)))**2 == col_count :
    #   root_count = math.floor(math.sqrt(col_count))
    #   starter = math.floor(self.index / col_count / root_count) * col_count * root_count + math.floor((self.index % col_count) / root_count) * root_count
    #   for j in range(root_count) :
    #     for i in range(starter + j * col_count, starter + j * col_count + root_count) :
    #       if i != self.index :
    #         self.box_neighbours.append(i)


    # self.diagonal_neighbours = []
    # current_row = math.floor(self.index / col_count) + 1
    # current_col = (self.index % col_count) + 1
    # finding = True
    # distance = 1
    # while finding :
    #   found = len(self.diagonal_neighbours)
    #   candidate_row = current_row - distance
    #   candidate_col = current_col - distance
    #   if candidate_row >= 1 and candidate_col >=1 :
    #     self.diagonal_neighbours.append((candidate_row - 1) * col_count + (candidate_col - 1))
    #   candidate_row = current_row - distance
    #   candidate_col = current_col + distance
    #   if candidate_row >= 1 and candidate_col <= col_count :
    #     self.diagonal_neighbours.append((candidate_row - 1) * col_count + (candidate_col - 1))
    #   candidate_row = current_row + distance
    #   candidate_col = current_col - distance
    #   if candidate_row <= row_count and candidate_col >=1 :
    #     self.diagonal_neighbours.append((candidate_row - 1) * col_count + (candidate_col - 1))
    #   candidate_row = current_row + distance
    #   candidate_col = current_col + distance
    #   if candidate_row <= row_count and candidate_col <= col_count :
    #     self.diagonal_neighbours.append((candidate_row - 1) * col_count + (candidate_col - 1))
    #   distance += 1  
    #   finding = (len(self.diagonal_neighbours) > found)
    # # max_index = row_count * col_count -1
    # current_index = self.index
    # target_index = current_index - col_count - 1
    # while (target_index >= 0) :
    #   current_index = target_index      
    #   target_index = current_index - col_count - 1
    # self.diagonal_neighbours.append(current_index)
    # target_index = current_index + col_count + 1
    # while (target_index <= max_index) :
    #   current_index = target_index
    #   self.diagonal_neighbours.append(current_index)
    #   target_index = current_index + col_count + 1
    # current_index = self.index
    # target_index = current_index - col_count + 1
    # while (target_index >= col_count - 1) :
    #   current_index = target_index
    #   target_index = current_index - col_count + 1
    # self.diagonal_neighbours.append(current_index)
    # target_index = current_index + col_count - 1
    # while (target_index <= max_index - col_count + 1) :
    #   current_index = target_index
    #   self.diagonal_neighbours.append(current_index)
    #   target_index = current_index + col_count - 1
    # self.diagonal_neighbours = [i for i in self.diagonal_neighbours if i != self.index]
    self.diagonal_neighbours.sort()

    self.knight_neighbours = []
    if self.index - 2 * col_count >= 0 and (self.index + 1) % col_count != 0 :
      self.knight_neighbours.append(self.index - 2 * col_count + 1)
    if self.index - col_count >= 0 and not((self.index + 1) % col_count == 0 or (self.index + 2) % col_count == 0) :
      self.knight_neighbours.append(self.index - col_count + 2)
    if self.index + col_count < row_count * col_count and not((self.index + 1) % col_count == 0 or (self.index + 2) % col_count == 0) :       
      self.knight_neighbours.append(self.index + col_count + 2)
    if self.index + 2 * col_count < row_count * col_count and (self.index + 1) % col_count != 0 :
      self.knight_neighbours.append(self.index + 2 * col_count + 1)
    if self.index + 2 * col_count < row_count * col_count and self.index % col_count != 0 :
      self.knight_neighbours.append(self.index + 2 * col_count - 1)
    if self.index + col_count < row_count * col_count and not (self.index % col_count == 0 or (self.index -1) % col_count == 0) :
      self.knight_neighbours.append(self.index + col_count - 2)
    if self.index - col_count >= 0  and not (self.index % col_count == 0 or (self.index -1) % col_count == 0) :
      self.knight_neighbours.append(self.index - col_count - 2)
    if self.index - 2 * col_count >= 0  and self.index % col_count != 0 :
      self.knight_neighbours.append(self.index - 2 * col_count - 1)
    
    self.unique_neighbours = []
    if "Unique Row Constraint" in self.constraints :
      self.unique_neighbours += self.row_neighbours[:]
    if "Unique Column Constraint" in self.constraints :
      self.unique_neighbours += self.col_neighbours[:]
    if "Unique Box Constraint" in self.constraints :
      self.unique_neighbours += self.box_neighbours[:]
    if "Main Diagonal Constraint" in self.constraints :
      pass
    if "Near Diagonal Constraint" in self.constraints :
      pass
    if "King Constraint" in self.constraints :
      self.unique_neighbours += self.nearest_neighbours[:]
    if "Knight Constraint" in self.constraints :
      self.unique_neighbours += self.knight_neighbours[:]
    if "Bishop Constraint" in self.constraints :
      self.unique_neighbours += self.diagonal_neighbours[:]

    self.unique_neighbours = list(set(self.unique_neighbours))
    self.unique_neighbours.sort()
    

    # Features
    # self.flag_status = False
    # self.flag_colour = None
    # self.pointer_status = False
    # self.pointer_colour = None
    # self.pointer_orient = 0
    # self.mine_status = False
    # self.mine_flavour = None

    
    
    # self.cpu_solve_status = CellStatus.UNSOLVED
    # self.solution = None
    # self.guess = None
    # 
    
    # self.mark_status = False
    # self.mark_colour = None
    # self.colour = self.choose_colour()
    


  
   
    
        
    # 
    # # main diagonal        
    # self.on_main_diagonal = [False, False]
    # self.main_diagonal_neighbours = [[],[]]
    # for diagonal in range(2) :
    #   if self.index in diagonals[diagonal] :
    #     self.on_main_diagonal[diagonal] = True
    #     self.main_diagonal_neighbours[diagonal] = diagonals[diagonal][:]
    #     self.main_diagonal_neighbours[diagonal].remove(self.index)
    # # chess constraints
    
    # self.knight_neighbours = []
    # if self.index - 2 * col_count >= 0 and (self.index + 1) % col_count != 0 :
    #   self.knight_neighbours.append(self.index - 2 * col_count + 1)
    # if self.index - col_count >= 0 and not((self.index + 1) % col_count == 0 or (self.index + 2) % col_count == 0) :
    #   self.knight_neighbours.append(self.index - col_count + 2)
    # if self.index + col_count < row_count * col_count and not((self.index + 1) % col_count == 0 or (self.index + 2) % col_count == 0) :       
    #   self.knight_neighbours.append(self.index + col_count + 2)
    # if self.index + 2 * col_count < row_count * col_count and (self.index + 1) % col_count != 0 :
    #   self.knight_neighbours.append(self.index + 2 * col_count + 1)
    # if self.index + 2 * col_count < row_count * col_count and self.index % col_count != 0 :
    #   self.knight_neighbours.append(self.index + 2 * col_count - 1)
    # if self.index + col_count < row_count * col_count and not (self.index % col_count == 0 or (self.index -1) % col_count == 0) :
    #   self.knight_neighbours.append(self.index + col_count - 2)
    # if self.index - col_count >= 0  and not (self.index % col_count == 0 or (self.index -1) % col_count == 0) :
    #   self.knight_neighbours.append(self.index - col_count - 2)
    # if self.index - 2 * col_count >= 0  and self.index % col_count != 0 :
    #   self.knight_neighbours.append(self.index - 2 * col_count - 1)
    # self.bishop_neighbours = []
    # '''


   
   

    # Cages
    
    # sum cage
    # self.in_sum_cage = False
    # self.sum_cage_total_post = False
    # self.sum_cage_total = None
    # self.sum_cage_neighbours = []
    # # gate
    # N, E, S, W
    # self.in_gate = False
    # self.gates = [False] * 4
    # self.gate_flavours = [None] * 4
    # n-omino
    # self.in_nomino = False
    # self.nomino_neighbours = []
    # self.nomino_size = 0
    # # hub
    # NE, SE, SW, NW
    # self.in_hub = False
    # self.hubs = [False] * 4
    # self.hub_keys = [None] * 4

    # lines
    # renbans
    # self.in_renban = False
    # self.renban_neighbours = [[]]
    # self.renban_down = [None]
    # self.renban_up = [None]
    # thermos
    # self.in_thermo = False
    # self.thermo_bulb = [False]
    # self.thermo_neighbours = [[]]
    # self.thermo_down = [None]
    # self.thermo_up = [None]
    # arrows
    # self.in_arrow = False
    # self.arrow_bulb = [False]
    # self.arrow_neighbours = [[]]
    # whispers
    # self.in_whisper = False
    # self.whisper_neighbours = [[]]
    # self.whisper_down = [None]
    # self.whsiper_up = [None]
    # zippers
    # self.in_zipper = False
    # self.zipper_value = [None]
    # self.zipper_middle = [False]
    # self.distance = [None] 
    # self.zipper_partner = [None]
    # self.zipper_neighbours = [[]]

    # kakuro (convention = down, right)
    # self.kakuro_sign = False
    # self.in_kakuro = [False, False]
    # self.kakuro_values = [None, None]
    # self.kakuro_neighbours = [[], []]

    # star battle
    # self.in_two_touch = False 


    # in play
    
  def reset_allow_forbid(self) :
    self.allowed = self.alphabet[:]
    self.forbidden = []

  def set(self, set_value) :
    if self.entry_mut :
      self.status = CellStatus.ENTERED
      self.entry = set_value
      self.pencils = []
      self.corner_pencils = []
      self.allowed = []
      self.allowed.append(self.entry)
      self.forbidden = self.alphabet[:]
      self.forbidden.remove(self.entry)
    return self.entry_mut

  def rubout(self) :
    if self.entry_mut :
      self.status = CellStatus.VIRGIN
      self.entry = None
    self.pencils = []
    self.corner_pencils = []
    self.reset_allow_forbid()  
    return self.entry_mut 

  def pencil(self, pencil_value, mode) :
    if self.entry_mut :
      if CellStatus.PENCILLED or CellStatus.VIRGIN :
        if mode == 1 :  
          if pencil_value not in self.pencils :
            self.pencils.append(pencil_value)
            self.pencils.sort()
            self.status = CellStatus.PENCILLED
          else :
            self.pencils.remove(pencil_value)
        elif mode == 2 : 
          if pencil_value not in self.corner_pencils :
            self.corner_pencils.append(pencil_value)
            self.corner_pencils.sort()
            self.status = CellStatus.PENCILLED
          else :
            self.corner_pencils.remove(pencil_value)
      if len(self.pencils) == 0 and len(self.corner_pencils) == 0 : 
          self.status = CellStatus.VIRGIN
    return self.entry_mut
    


  def choose_colour(self) :
    # if self.hover_status and self.chosen_status :
    #   return k.HOVER_CHOSEN_COLOUR
    # elif self.hover_status :
    #   return k.HOVERCOLOUR
    # elif self.chosen_status :
    #   return k.CHOSENCOLOUR 
    if self.status == CellStatus.VIRGIN :
      return k.VIRGIN_COLOUR
    #elif self.status == CellStatus.META :
    #  return k.META_COLOUR
    elif self.status == CellStatus.ENTERED :
      return k.ENTERED_COLOUR 
    elif self.status == CellStatus.PENCILLED :
      return k.PENCILLED_COLOUR
    # elif self.status == CellStatus.ERROR :
    #   return k.ERRORCOLOUR
    else :
      printf(f'Unknown cell state for Cell {self.index}')
      return k.WINE

  def choose_text_colour(self) :
    if self.status == CellStatus.VIRGIN :
      return k.VIRGIN_TEXT_COLOUR
    #elif self.status == CellStatus.META :
    #  return k.META_TEXT_COLOUR
    elif self.status == CellStatus.ENTERED :
      if self.entry_mut :
        return k.MUTABLE_TEXT_COLOUR
      else :
        return k.IMMUTABLE_TEXT_COLOUR
    elif self.status == CellStatus.PENCILLED :
      return k.PENCILLED_TEXT_COLOUR
    #elif self.status == CellStatus.ERROR :
    #  return k.ERROR_TEXT_COLOUR
    else :
      return k.TEXT_COLOUR



  

  def given(self) :
    if self.status == CellStatus.ENTERED :
      self.forbidden = self.alphabet[:]
      self.forbidden.remove(self.entry)
      self.allowed = []
      self.allowed.append(self.entry)
      return True
    return False

  def banish(self, naughty) :
    # banish naughty value from allowed to forbidden for a specific cell
    if naughty in self.allowed[:] :
      self.forbidden.append(naughty)
      self.forbidden.sort()
      self.allowed.remove(naughty)
      return True
    return False

  
      
  
  
  def pencil_allows(self) :
    if self.status == CellStatus.VIRGIN :
      self.status = CellStatus.PENCILLED
      self.pencils = self.allowed[:]
      return True
    return False

 
  def score(self) :
    return len(self.forbidden)      
  

  
      

  # def guess_cell(self, guess, alphabet) :
  #   if self.status != CellStatus.SET :
  #     self.pencils = []
  #     self.corner_pencils = []
  #     self.forbidden = alphabet[:]
  #     self.forbidden.remove(guess)
  #     self.allowed = [guess]
  #     self.guess = guess
  #     self.status = CellStatus.GUESSED

  # def champion(self, known) :
  #   # banish all values except designated from allowed to forbidden for a specific cell
  #   banish_list = []
  #   for allow in self.allowed[:] :
  #     if allow != known :
  #       if self.banish(allow) :
  #         banish_list.append(allow)
  #   return banish_list      

  


  def hover_cell(self) :
    self.hover = True
    return self.index
    
  def unhover_cell(self) :
    self.hover = False
    return self.index
  #
 

  




    
    

  
    
