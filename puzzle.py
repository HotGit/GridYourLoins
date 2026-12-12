import konstants as k


# import json
# from cell import Cell, CellStatus, MineFlavour # MetaFlavour
# from nomino import Nomino, Ramp, NominoStyle


# import pygame as pg


# import auxiliary as aux
# import math
# import time
# import itertools

class Puzzle:
  def __init__(self) :
    self.title = "New Puzzle"
    self.row_count = 0
    self.col_count = 0
    self.cell_count = 0
    self.alphabet = []
    self.cells = []
    self.constraints = []
    self.nominoes = []
    self.rules = ""
    



  @classmethod
  def puzzle_from_dict(cls, dictname) :

    try:
      self.title = puzzle_dict["title"]
    except :
      self.title = 'Title'
    try :
      self.c_size = puzzle_dict["cell_size"]
    except :
      self.c_size = k.CELL_SIZE
    self.row_count = int(puzzle_dict["rows"])
    try :
      self.t_frame = int(puzzle_dict["t_frame"])
    except :
      self.t_frame = 0
    try :  
      self.b_frame = int(puzzle_dict["b_frame"])
    except :
      self.b_frame = 0
    self.col_count = int(puzzle_dict["cols"])
    try :
      self.l_frame = int(puzzle_dict["l_frame"])
    except :
      self.l_frame = 0
    try :  
      self.r_frame = int(puzzle_dict["r_frame"])
    except :
      self.r_frame = 0

    self.cell_count = self.row_count * self.col_count
    
    try :  
      self.constraints = puzzle_dict["constraints"]
    except :
      self.constraints = []
    self.alphabet = puzzle_dict["alphabet"]
    
    try :
      self.rules = puzzle_dict["rules"]
    except :
      self.rules = ''

    self.mark_style_limit = len(k.MARKSTYLE)
    self.mark_style_index = 0
    try : 
      self.palette = puzzle_dict["palette"]
    except :
      self.palette = k.MARKCOLOUR  
    self.mark_colour_index = 0
    self.mark_colour_limit = len(self.palette)
    
    self.cells = []
    for i in range(0, self.cell_count):
      self.cells.append(Cell(i, self.c_size, self.row_count, self.t_frame, self.b_frame, self.col_count, self.l_frame, self.r_frame, self.constraints, self.alphabet))

    try :
      for mark in puzzle_dict['marks']['immutable'] :
        index = int(mark[0])
        marks = mark[1]
        self.cells[index].marks = marks
        for specific in self.cells[index].marks :
          specific['mutability'] = False
    except :
        print(f'No immutable marks found for puzzle: {self.title}')

    try :
      for mark in puzzle_dict['marks']['mutable'] :
        index = int(mark[0])
        marks = mark[1]
        self.cells[index].marks = marks
        for specific in self.cells[index].marks :
          specific['mutability'] = True
    except :
        print(f'No mutable marks found for puzzle: {self.title}')

    try :
      for entry in puzzle_dict['entries']['immutable'] :
        index = int(entry[0])
        value = entry[1]
        mut = False
        self.cells[index].entry = value
        self.cells[index].entry_mut = mut
        self.cells[index].status = CellStatus.ENTERED
        #self.cells[index].meta = MetaFlavour.NOT_META
        #self.cells[index].given()
    except :
      print(f'No immutable entries found for puzzle: {self.title}')
    
    try :
      for entry in puzzle_dict['entries']['mutable'] :
        index = int(entry[0])
        value = entry[1]
        mut = True
        self.cells[index].entry = value
        self.cells[index].entry_mut = mut
        self.cells[index].status = CellStatus.ENTERED
        #self.cells[index].meta = MetaFlavour.NOT_META
        #self.cells[index].given()
    except :
      print(f'No mutable entries found for puzzle: {self.title}')


    self.nominoes = []
    try: 
      nomino_list = puzzle_dict['nominoes']
      for nomino_dict in nominoe_list :
        flavour = nomino_dict["flavour"]
        members = nomino_dict["members"]
        uniqueness = nomino_dict["uniqueness"]
        
        if flavour == 'vanilla' :
          nomino = Nomino(members, uniqueness)
        elif flavour == 'wormhole' :
          pass
        elif flavour == 'ramp' :
          lower_cell = nomino_dict["lower_cell"]
          upper_cell = nomino_dict["upper_cell"]
          nomino = Ramp(members, lower_cell, upper_cell)
        else :
          print(f'Unknown flavour of nomino')

        self.nominoes.append(nomino)     
    except :
      print(f'No nominoes for puzzle: {self.title}')
      self.nominoes = []


    


    # add fog boolean and fog path (answers required to reveal path)

    #self.rules_text = puzzle_dict["rules"]
    #self.palette = None
    
    self.instruction = [''] * k.INSTRUCTIONS

    
    #   self.log = []
  #   self.neighbourhoods = []
  #   self.guesses = []
  #   self.guess_count = 0

# this stuff below shouldn't be in puzzle class
    
    # appearance
    self.width = self.col_count * (self.c_size + k.THIN_LINE) + k.THIN_LINE
    self.height = self.row_count * (self.c_size + k.THIN_LINE) + k.THIN_LINE
    if "Unique Box Constraint" in self.constraints and self.col_count == self.row_count and math.sqrt(self.col_count) == math.floor(math.sqrt(self.col_count)) :
      quantity = math.floor(math.sqrt(self.col_count) + 1)
      self.width += k.FAT_LINE * quantity
      self.height += k.FAT_LINE * quantity
    self.background = k.PUZZLE_BG_COLOUR
    self.debug = True
    
    # resolution
    self.mouse_live = False
    self.live_index = None
    self.chosen = []
    self.entries = []
    self.entry_count = 0
    self.entry_mode = 0 # value, pencil, corner-pencil
    self.needs_checkup = False
    self.solve_path = []
    #self.score = self.tally_score()
    #self.score_max = self.tally_max_score()



    try :
      self.solution = puzzle_dict["solution"]
    except :  
      self.solution = []

  @classmethod
  def puzzle_from_file(cls, filename) :
    with open(filename, 'r') as pfile:
      puzzle_dict = json.load(pfile)
    print(f'Reading puzzle from file {filename}:  {puzzle_dict}')
    return cls(puzzle_dict)

  def __repr__(self) :
    pass

  def __str__(self) :
    output = ""
    output += f"Title: {self.title}\n"
    output += f"{self.row_count}x{self.col_count} puzzle\n"
    output += f"Alphabet: {self.alphabet}\n"
    if self.row_count > 0 and self.col_count > 0 :
      roof = chr(0x250C) + (chr(0x2500) * 3 + chr(0x252C)) * (self.col_count - 1) + (chr(0x2500) * 3 + chr(0x2510)) + "\n"
      for i in range(self.row_count) :
        pass
      floor = chr(0x2514) + (chr(0x2500) * 3 + chr(0x2534)) * (self.col_count - 1) + (chr(0x2500) * 3 + chr(0x2518)) + "\n"
      output += roof + floor
    return output
  

  def set_title(self, new_title) :
    self.title = new_title
    return True

  def set_row_count(self, new_row_count) :
    self.row_count = new_row_count
    self.cell_count = self.row_count * self.col_count
    self.alphabet = self.construct_alphabet()[:]
    return True    

  def set_col_count(self, new_col_count) :
    self.col_count = new_col_count
    self.cell_count = self.row_count * self.col_count
    self.alphabet = self.construct_alphabet()[:]
    return True   

  def construct_alphabet(self) :
    alphabet = []
    for i in range(0, max(self.row_count, self.col_count)): 
      alphabet.append(k.SYMBOL_UNIVERSE[i])
    return alphabet


  def deal_cells(self) :
    pass




    
  def clear_all_status(self) :
    self.clear_all_chosen()
    self.clear_all_error()
    self.clear_all_highlight()
  
  def clear_all_chosen(self) :
    for cell in self.cells :
      cell.chosen = False
    self.chosen = []  

  def clear_all_error(self) :
    for cell in self.cells :
      cell.error = False
    self.needs_checkup = False      

  def clear_all_highlight(self) :
    for cell in self.cells :
      cell.highlight = False  

 
# Saving feautres

  def lockdown(self) :
    # needs more immutability
    for cell in self.cells :
      for mark in cell.marks :
        mark['mutability'] = False
      if cell.status == CellStatus.ENTERED :
        cell.entry_mut = False
    self.entries = []
    self.entry_count = 0


  def save(self, partial = False) :
    puzzle_dict = {}
    puzzle_dict['title'] = self.title
    puzzle_dict['rows'] = self.row_count
    puzzle_dict['t_frame'] = self.t_frame    
    puzzle_dict['b_frame'] = self.b_frame
    puzzle_dict['cols'] = self.col_count
    puzzle_dict['l_frame'] = self.l_frame    
    puzzle_dict['r_frame'] = self.r_frame
    puzzle_dict['constraints'] = self.constraints
    puzzle_dict['alphabet'] = self.alphabet
    puzzle_dict['rules'] = self.rules

    print(f'Saving nominoes: {self.nominoes}')

    for nomino in self.nominoes :
      print(nomino)
      print(nomino.generate_dict())

    try :
      puzzle_dict['nominoes'] = [x.generate_dict() for x in self.nominoes]
    except :
      print('Could not handle nominoes')

    voids = []
    entries = {'immutable': [], 'mutable': []}
    pencils = []
    cpencils = []
    marks = {'immutable': [], 'mutable': []}
    for cell in self.cells :
      if cell.status == CellStatus.VOID:
        voids.append((cell.index, cell.tag))
      elif cell.status == CellStatus.ENTERED :
        if not cell.entry_mut :
          entries['immutable'].append((cell.index,cell.entry))
        else :
          entries['mutable'].append((cell.index,cell.entry))
      elif cell.status == CellStatus.PENCILLED :
          pencils.append((cell.index, cell.pencils))
          cpencils.append((cell.index, cell.corner_pencils))
      if len(cell.marks) > 0 :
        immutables = []
        mutables = []
        for specific in cell.marks :
          if not specific['mutability'] :
            del specific['mutability']
            immutables.append(specific)
          else :
            del specific['mutability']
            mutables.append(specific)
        if len(immutables) > 0 :
          marks['immutable'].append((cell.index, immutables))
        if len(mutables) > 0 :
          marks['mutable'].append((cell.index, mutables))
        




    puzzle_dict['voids'] = voids
    puzzle_dict['marks'] = marks
    puzzle_dict['entries'] = entries
    puzzle_dict['pencils'] = pencils
    puzzle_dict['cpencils'] = cpencils

    
    filename = k.PUZZLE_PATH + self.title
    if partial :
      filename += '_solve'

    puzzle_dict['solution'] = self.solution

    print('Writing puzzle data to file ' + filename +': ', puzzle_dict)
    with open(filename, "w") as pfile :
      json.dump(puzzle_dict, pfile, indent=2)





     # creating = True
      # passing = False
      
      
      #         # puzzle dimensions
        
              
      # if self.running :
      #   title = query_answers[0]
      #   box_constraint = rules_toggle[0]
      #   self.puzzle = Puzzle(title, row_count, col_count, box_constraint)
      #   self.puzzle.game = games[game_index]
      #   self.puzzle.alphabet = alphabet

      #   sudoku = (game_index == 0)
      #   main_diagonal = rules_toggle[1]
      #   near_diagonal = rules_toggle[2]
      #   king_constraint = rules_toggle[3]
      #   knight_constraint = rules_toggle[4]
      #   bishop_constraint = rules_toggle[5]
      #   whisper_constraint = rules_toggle[6]

      #   self.puzzle.sudoku = sudoku
      #   self.mode = 'setting'
      #   self.run()
      #   self.puzzle_file = k.PUZZLE_PATH + title

      # # write puzzle JSON
      # if self.running and not self.resetting :
      #   
      #   if sudoku :
      #     if box_constraint :
      #       rules_list.append("sudoku_box")  
      #     if main_diagonal :
      #       rules_list.append("main_diagonal")
      #     if near_diagonal :
      #       rules_list.append("near_diagonal")
      #     if king_constraint :
      #       rules_list.append("king_constraint")
      #     if knight_constraint :
      #       rules_list.append("knight_constraint")
      #     if bishop_constraint :
      #       rules_list.append("bishop_constraint")
      #     if whisper_constraint :
      #       rules_list.append("whisper_constraint")
      #   puzzle_data["rules"] = rules_list
      #   void_list = []
      #   givens = {}
      #   for cell in self.puzzle.cells :
      #     if cell.status == CellStatus.VOID :
      #       void_list.append(cell.index)
      #     if cell.status == CellStatus.SET :
      #       givens[str(cell.index)] = str(cell.guess)
      #   puzzle_data["voids"] = void_list    
      #   puzzle_data["givens"] = givens

        
        
      #   # Cell Features
      #   flags = {}
      #   pointers = {}
      #   mines = {}
      #   for cell in self.puzzle.cells :
      #     if cell.flag_status :
      #       flags[str(cell.index)] = [cell.flag_colour[0],cell.flag_colour[1],cell.flag_colour[2]]
      #     if cell.pointer_status :
      #       pointers[str(cell.index)] = [cell.pointer_colour[0],cell.pointer_colour[1], cell.pointer_colour[2], cell.pointer_orient]
      #     if cell.mine_status :
      #       mines[str(cell.index)] = cell.mine_flavour

      #   puzzle_data["flags"] = flags
      #   puzzle_data["pointers"] = pointers
      #   puzzle_data["mines"] = mines

      #   # Cages
      #   puzzle_data["sum_cages"] = self.puzzle.sum_cages
      #   puzzle_data["gates"] = self.puzzle.gates
      #   puzzle_data["nominos"] = self.puzzle.nominos
      #   puzzle_data["hubs"] = self.puzzle.hubs

      #   # Lines
      #   puzzle_data["renbans"] = self.puzzle.renbans
      #   puzzle_data["thermos"] = self.puzzle.thermos
      #   puzzle_data["arrows"] = self.puzzle.arrows
      #   puzzle_data["whispers"] = self.puzzle.whispers
      #   puzzle_data["zippers"] = self.puzzle.zippers

      #   puzzle_data["text"] = rules_text


      #   #kakuro = False
      #   #kakuros = {}    
      #   #if cell.kakuro_sign == True :
      #   #  kakuro = True 
      #   #  kakuros[str(cell.index)] = [str(cell.kakuro_values[0]),str(cell.kakuro_values[1])]                 
      #   # puzzle_data["kakuros"] = kakuros

      #   print('Data is ', puzzle_data)
      #   with open(self.puzzle_file, "w") as pfile :
      #     json.dump(puzzle_data, pfile, indent=2)


  def flush(self) :
    for cell in self.cells :
      cell.rubout()

  

  def pencil_allows(self) :
    for cell in self.cells :
      cell.pencil_allows()

  def tally_score(self) :
    score = 0
    for cell in self.cells :
      score += cell.score()
    return score

  def tally_max_score(self) :
    return self.cell_count * (len(self.alphabet) - 1)
  
    
    
    # self.voids = []
    # self.void_count = 0


   




    

  #   self.box_constraint = box_constraint
  #   if box_constraint and col_count == row_count and math.sqrt(col_count) == math.floor(math.sqrt(col_count)) :
  #     quantity = math.floor(math.sqrt(col_count) + 1)
  #     self.width += k.FAT_LINE * quantity
  #     self.height += k.FAT_LINE * quantity
  #   else :
  #     self.box_constraint = False

  
  
  #   

  #   self.rows = []
  #   for row_counter in range(row_count) :
  #     row_members = []
  #     for col_counter in range(col_count) :
  #       row_members.append(col_counter + row_counter * col_count)
  #     self.rows.append(row_members)
  #   print('Rows: ',self.rows)  

  #   self.cols = []
  #   for col_counter in range(col_count) :
  #     col_members = []
  #     for row_counter in range(row_count) :
  #       col_members.append(col_counter + row_counter * col_count)
  #     self.cols.append(col_members)  
  #   print('Cols: ',self.cols)

  #   self.boxes = []
  #   if self.box_constraint :
  #     dim = self.col_count
  #     root_dim = math.floor(math.sqrt(dim))
  #     for box_counter in range(dim) :
  #       box_members = []
  #       for counter in range(dim) :
  #         box_members.append(math.floor(counter/root_dim) * dim  + (counter % root_dim) 
  #                            + (box_counter % root_dim) * root_dim + math.floor(box_counter/root_dim) * dim * root_dim )  
  #       self.boxes.append(box_members)
  #     print('Boxes: ',self.boxes)

  #   # sudoku
  #   self.sudoku = False
  #   # additional constraints
  #   self.main_diagonal = False
  #   self.near_diagonal = False
  #   self.king = False
  #   self.bishop = False
  #   self.knight = False
    
  #   self.diagonals = [[],[]]
  #   if self.row_count == self.col_count:
  #     for i in range(self.row_count) :
  #       self.diagonals[0].append(self.row_count * i + i)
  #       self.diagonals[1].append(self.row_count * (i + 1) - (i + 1))
  #     print('Diagonals: ',self.diagonals)

  #   self.crosses = []
  #   for index in range(self.cell_count) :
  #     members = [index]
  #     if index - col_count >= 0 :
  #       members.append(index - col_count)
  #     if index % col_count != 0 :
  #       members.append(index - 1)
  #     if (index + 1) % col_count != 0 :
  #       members.append(index + 1)
  #     if index + col_count < self.cell_count :
  #       members.append(index + col_count)
  #     self.cells[index].cross_neighbours = members[1:]  
  #     self.crosses.append(members)
  #   print('Crosses: ',self.crosses)

  #   self.near_diagonals = []
  #   for index in range(self.cell_count) :
  #     members = [index]
  #     if index - col_count >= 0 and index % col_count != 0 : 
  #       members.append(index - col_count - 1)
  #     if index - col_count >= 0 and (index + 1) % col_count != 0 :
  #       members.append(index - col_count + 1)
  #     if index + col_count < col_count * row_count and index % col_count != 0 :  
  #       members.append(index + col_count - 1)
  #     if index + col_count < col_count * row_count and (index + 1) % col_count != 0 :  
  #       members.append(index + col_count + 1)
  #     self.cells[index].diagonal_neighbours = members[1:]
  #     self.cells[index].king_neighbours = self.cells[index].cross_neighbours[:] + self.cells[index].diagonal_neighbours[:]  
  #     self.near_diagonals.append(members)
  #   print('Near diagonals: ',self.near_diagonals)

  #   self.knights = []
  #   for index in range(self.cell_count) :
  #     members = [index]
  #     if index - 2 * col_count >= 0  and index % col_count != 0 :
  #       members.append(index - 2 * col_count - 1)
  #     if index - 2 * col_count >= 0 and (index + 1) % col_count != 0 :
  #       members.append(index - 2 * col_count + 1)
  #     if index - col_count >= 0  and not (index % col_count == 0 or (index -1) % col_count == 0) :
  #       members.append(index - col_count - 2)
  #     if index - col_count >= 0 and not((index + 1) % col_count == 0 or (index + 2) % col_count == 0) :
  #       members.append(index - col_count + 2)
  #     if index + col_count < self.cell_count and not (index % col_count == 0 or (index -1) % col_count == 0) :
  #       members.append(index + col_count - 2)
  #     if index + col_count < self.cell_count and not((index + 1) % col_count == 0 or (index + 2) % col_count == 0) :       
  #       members.append(index + col_count + 2)
  #     if index + 2 * col_count < self.cell_count and index % col_count != 0 :
  #       members.append(index + 2 * col_count - 1)
  #     if index + 2 * col_count < self.cell_count and (index + 1) % col_count != 0 :
  #       members.append(index + 2 * col_count + 1)
  #     self.knights.append(members)
  #   print('Knights:', self.knights)

  #   # add bishops


  #   # features
  #   # mines
  #   # index, flavour
  #   self.mine = False
  #   self.mines = []

  #   # cages
  #   # sum cages
  #   # sum, [index_1, ..., index_n]
  #   self.sum_cage = False
  #   self.sum_cages = []
  #   self.sum_cage_complexity = 2
  #   # gates
  #   # [index_0, index_1], operation (+, *, Σ), argument
  #   self.gate = False
  #   self.gates = []
  #   #nominos
  #   # [index_0, ..., index_n-1]
  #   self.nomino = False
  #   self.nominos = []
  #   #hubs
  #   # [index_0, ..., index_3], [value_0, ..., value_3]
  #   self.hubs = False
  #   self.hubs = [] 

  #   # lines
  #   # renbans
  #   # [index_0, ..., index_n-1]
  #   self.renban = False
  #   self.current_renban = []
  #   self.renbans = []
  #   # thermos
  #   # [index_0 (bulb), ..., index_n-1]
  #   self.thermo = False
  #   self.current_thermo = []
  #   self.thermos = []
  #   # arrows
  #   # [index_0 (bulb), ..., index_n-1]
  #   self.arrow = False
  #   self.current_arrow = []
  #   self.arrows = []
  #   # whispers
  #    # [index_0, ..., index_n-1]
  #   self.whisper = False
  #   self.whisper_constraint = False
  #   self.current_whisper = []
  #   self.whispers = []
  #   # zippers
  #   # [index_0, ..., index_n-1]
  #   self.zipper = False
  #   self.current_zipper = []
  #   self.zippers = []
    
  #   # kakuro
  #   self.kakuro = False
  #   self.kakuro_cages = []
  #   # star battle
  #   self.battle = False
  #   self.current_battle = []
  #   self.battle_cages = []
  #   # picross
  #   self.picross = False
  #   self.picross_guides = []
  #   # kenken
  #   self.kenken = False
  #   self.current_kenken = []
  #   self.kenken_cages = []

  #   
  #   self.debug = False

  #   self.solve_start_time = None
  #   self.play_duration = None
  #   self.cpu_solve_duration = None
    
  #   self.solution = False
  #   self.givens = []
  #   self.given_count = 0
  #   self.solves = []
  #   self.solve_count = 0
    

  
  #   
  #   self.mark_index = k.MARKCOLOUR_INDEX
  #   self.mark_colour = k.MARKCOLOUR[self.mark_index]
    
  #   self.score_max = 0
  #   self.score_cpu_solve = 0
  #   self.score_solve = 0

 

     
    return True         

  def update(self) :
    pass    

    # self.instruction[1] = '[a] Undo guess [c] Check puzzle [h] Hint [i] Full pencil [j] Clear pencils'

  #   if mode == 'setting' :
  #     self.instruction[0] = self.game
  #     self.instruction[1] = 'Setting mode' 
  #     if self.sudoku :
  #       self.instruction[2] = 'Enter set values. [DEL] or [BACKSPACE] to delete.  [ESC] to exit.'
  #       self.instruction[3] = 'Features: [a] Feature Colour [b] Flag [c] Pointer [d] Rotate [e] Mine [j] Void'
  #       self.instruction[4] = 'Cages: [k] Sum [m] Gate [n] N-omino [o] Hub'
  #       self.instruction[5] = 'Lines: [r] Renban [t] Thermo [v] Arrow  [w] Whisper [z] Zipper '
  #       self.instruction[6] = 'When finished: [#] Save [;] Restart'
  #       self.instruction[7] = '[.] Toggle Debug Mode'
  #       if self.rules_text != '' :
  #         self.instruction[8] = 'Additional text: ' + self.rules_text
  #     elif self.kakuro :
  #       self.instruction[2] = 'Enter set values. [DEL] or [BACKSPACE] to delete.  [ESC] to exit.'
  #       self.instruction[3] = '[C] Clue [V] Void'
  #       self.instruction[6] = 'When finished: [#] Save [;] Restart'  
  #   elif mode == 'solving' :
  #     self.instruction[0] = self.game
  #     self.instruction[1] = 'Solving mode (Input mode: ' + ['Guessing', 'Pencilling', 'Corner Pencillng'][self.entry_mode] + ' )'
  #     self.instruction[2] = '[a] Undo guess [c] Check puzzle [h] Hint [i] Full pencil [j] Clear pencils'
  #     self.instruction[3] = '[m] Mark cell [n] Mark colour [p] Pencil mode'
  #     self.instruction[4] = '[v] Void cell [x] Reveal answer [z] Reveal all answers'
  #     self.instruction[5] = '[.] Toggle Debug Mode'
  #     if self.rules_text != '' :
  #       self.instruction[6] = 'Additional text: ' + self.rules_text
  #     else :
  #       self.instruction[6] = ''
  #     self.instruction[7] = ''
  #     self.update_score()
  #     self.instruction[8] = 'Score: ' + str(self.score_solve) + ' of ' + str(self.score_max) 

  #   else :
  #     for i in range(k.INSTRUCTIONS) :
  #       self.instruction[i] = ''
    for cell in self.cells :
      self.colour = cell.choose_colour()
      self.text_colour = cell.choose_text_colour()

         

  # def mine_input(self, cell_index, window) :
  #   query_count = 0
  #   query = ["Mine Flavour - [E]ven [O]dd [H]igh [L]ow : "]
  #   query_seek = ["Char"]
  #   query_answer = ''
  #   query_answers = []
  #   passing = False
  #   quizzing = True
  #   while quizzing:
  #     pg.draw.rect(window, 
  #                    k.YELLOW, 
  #                    pg.Rect(k.INQUIRY_X, 
  #                            k.INQUIRY_Y,
  #                            k.WINDOW_WIDTH - 2 * k.MARGIN, 
  #                            k.TEXT_FONT_SIZE * 5))
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
  #     for i in range(query_count) :
  #       text = font.render(query[i] + query_answers[i], True, k.BLACK)
  #       window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
  #     text = font.render(query[query_count] + query_answer, True, k.BLACK)
  #     window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
  #     for event in pg.event.get() :
  #       if event.type == pg.QUIT :
  #         quizzing = False
  #         self.running = False
  #       elif event.type == pg.KEYDOWN :
  #         if event.key == pg.K_ESCAPE :
  #           quizzing = False
  #           self.running = False
  #         elif event.key == pg.K_BACKSPACE :
  #           query_answer = query_answer[:-1]
  #         elif event.key == pg.K_RETURN :
  #           if query_seek[query_count] == "Char" :
  #             passing = aux.handle_char(query_answer, ['e', 'o', 'h', 'l'])
  #           if not passing :
  #             query_answer = ''
  #         else :
  #           query_answer += event.unicode
  #       if passing :
  #         query_answers.append(query_answer)
  #         query_answer = ''
  #         query_count += 1
  #         passing = False
  #       if query_count >= len(query) :
  #         quizzing = False
  #       pg.display.update()
  #   self.cells[cell_index].mine = True
  #   if query_answers[0] == 'e' :
  #     self.cells[cell_index].mine_flavour = MineFlavour.EVEN
  #   elif query_answers[0] == 'o' :
  #     self.cells[cell_index].mine_flavour = MineFlavour.ODD
  #   elif query_answers[0] == 'h' :
  #     self.cells[cell_index].mine_flavour = MineFlavour.HIGH
  #   elif query_answers[0] == 'l' :
  #     self.cells[cell_index].mine_flavour = MineFlavour.LOW

  # def make_cage(self) : 
  #   cage_cells = []
  #   for cell in self.cells :
  #     if cell.chosen_status :
  #       cage_cells.append(int(cell.index))
  #   if self.is_contiguous(cage_cells) :
  #     return cage_cells
  #   else :
  #     return []

  # def is_contiguous(self, cage_cells) :
  #   if len(cage_cells) == 0 :
  #     return False
  #   size = len(cage_cells)
  #   construct_cage = []
  #   construct_cage.append(cage_cells[0])
  #   constructing_index = 0
  #   while True:
  #     spread = self.cells[construct_cage[constructing_index]].cross_neighbours
  #     for i in range(len(spread)) :
  #       if (spread[i] in cage_cells) and not (spread[i] in construct_cage) :
  #         construct_cage.append(spread[i])
  #     if len(construct_cage) == len(cage_cells) :
  #       return True
  #     constructing_index += 1
  #     if constructing_index >= len(construct_cage) :
  #       return False     

  # def is_pair(self, cage_cells) :
  #   if len(cage_cells) != 2 :
  #     return False
  #   if (cage_cells[1] - cage_cells[0] == 1) :
  #     return (cage_cells[1] % self.col_count != 0 )
  #   return (cage_cells[1] - cage_cells[0] == self.col_count) 
  
  # def is_quartet(self, cage_cells) :
  #   if len(cage_cells) != 4 :
  #     return False
  #   root = min(cage_cells)
  #   if (root + 1) % self.col_count == 0 :
  #     return False
  #   if (root + self.col_count) > self.cell_count :
  #     return False
  #   return ((root + 1) in cage_cells) and ((root + self.col_count) in cage_cells) and ((root + self.col_count + 1) in cage_cells)

  # def sum_cage_input(self, sum_cage, window):
  #   query_count = 0
  #   query = ["Cage Total: "]
  #   query_seek = ["Int"]
  #   query_answer = ''
  #   query_answers = []
  #   passing = False
  #   quizzing = True
  #   while quizzing:
  #     pg.draw.rect(window, 
  #                    k.YELLOW, 
  #                    pg.Rect(k.INQUIRY_X, 
  #                            k.INQUIRY_Y,
  #                            k.WINDOW_WIDTH - 2 * k.MARGIN, 
  #                            k.TEXT_FONT_SIZE * 5))
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
  #     for i in range(query_count) :
  #       text = font.render(query[i] + query_answers[i], True, k.BLACK)
  #       window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
  #     text = font.render(query[query_count] + query_answer, True, k.BLACK)
  #     window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
  #     for event in pg.event.get() :
  #       if event.type == pg.QUIT :
  #         quizzing = False
  #         self.running = False
  #       elif event.type == pg.KEYDOWN :
  #         if event.key == pg.K_ESCAPE :
  #           quizzing = False
  #           self.running = False
  #         elif event.key == pg.K_BACKSPACE :
  #           query_answer = query_answer[:-1]
  #         elif event.key == pg.K_RETURN :
  #           if query_seek[query_count] == "Int" :
  #             passing = aux.handle_int(query_answer, 1, 55)
  #           if not passing :
  #             query_answer = ''
  #         else :
  #           query_answer += event.unicode
  #       if passing :
  #         query_answers.append(query_answer)
  #         query_answer = ''
  #         query_count += 1
  #         passing = False
  #       if query_count >= len(query) :
  #         quizzing = False
  #       pg.display.update()
  #   for cell_index in sum_cage :
  #     self.cells[cell_index].chosen_status = False
  #   self.cells[int(sum_cage[0])].sum_cage_total_post = True 
  #   self.sum_cages.append([int(query_answers[0]), sum_cage])
    
  # def gate_input(self, gate_cage, window):
  #   query_count = 0
  #   query = ["Gate Operation (+, *, [s]um): ","Value: "]
  #   query_seek = ["Chars", "Int"]
  #   query_answer = ''
  #   query_answers = []
  #   passing = False
  #   quizzing = True
  #   while quizzing:
  #     pg.draw.rect(window, 
  #                    k.YELLOW, 
  #                    pg.Rect(k.INQUIRY_X, 
  #                            k.INQUIRY_Y,
  #                            k.WINDOW_WIDTH - 2 * k.MARGIN, 
  #                            k.TEXT_FONT_SIZE * 5))
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
  #     for i in range(query_count) :
  #       text = font.render(query[i] + query_answers[i], True, k.BLACK)
  #       window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
  #     text = font.render(query[query_count] + query_answer, True, k.BLACK)
  #     window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
  #     for event in pg.event.get() :
  #       if event.type == pg.QUIT :
  #         quizzing = False
  #         self.running = False
  #       elif event.type == pg.KEYDOWN :
  #         if event.key == pg.K_ESCAPE :
  #           quizzing = False
  #           self.running = False
  #         elif event.key == pg.K_BACKSPACE :
  #           query_answer = query_answer[:-1]
  #         elif event.key == pg.K_RETURN :
  #           if query_seek[query_count] == "Chars" :
  #             passing = aux.handle_char(query_answer, '+*s')
  #           elif query_seek[query_count] == "Int" :
  #             passing = aux.handle_int(query_answer, 1, 17)
  #           if not passing :
  #             query_answer = ''
  #         else :
  #           query_answer += event.unicode
  #       if passing :
  #         query_answers.append(query_answer)
  #         query_answer = ''
  #         query_count += 1
  #         passing = False
  #       if query_count >= len(query) :
  #         quizzing = False
  #       pg.display.update()
    
  #   for cell_index in gate_cage :
  #     self.cells[cell_index].chosen_status = False  
  #   if query_answers[0] == 's' :
  #     query_answers[0] = 'Σ'
  #   self.gates.append([gate_cage, query_answers[0], query_answers[1]])
    

  # def nomino_input(self, nomino, window):
  #   self.nominos.append(nomino)
  #   for cell_index in nomino :
  #     self.cells[cell_index].chosen_status = False

  # def hub_input(self, sum_cage, window):
  #   query_count = 0
  #   query = ["Hub Key 1 (0 to skip):", "Hub Key 2 (0 to skip):", "Hub Key 3 (0 to skip):", "Hub Key 4 (0 to skip):"]
  #   query_seek = ["Chars", "Chars", "Chars", "Chars"]
  #   query_answer = ''
  #   query_answers = []
  #   passing = False
  #   quizzing = True
  #   while quizzing:
  #     pg.draw.rect(window, 
  #                    k.YELLOW, 
  #                    pg.Rect(k.INQUIRY_X, 
  #                            k.INQUIRY_Y,
  #                            k.WINDOW_WIDTH - 2 * k.MARGIN, 
  #                            k.TEXT_FONT_SIZE * 5))
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
  #     for i in range(query_count) :
  #       text = font.render(query[i] + query_answers[i], True, k.BLACK)
  #       window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
  #     text = font.render(query[query_count] + query_answer, True, k.BLACK)
  #     window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
  #     for event in pg.event.get() :
  #       if event.type == pg.QUIT :
  #         quizzing = False
  #         self.running = False
  #       elif event.type == pg.KEYDOWN :
  #         if event.key == pg.K_ESCAPE :
  #           quizzing = False
  #           self.running = False
  #         elif event.key == pg.K_BACKSPACE :
  #           query_answer = query_answer[:-1]
  #         elif event.key == pg.K_RETURN :
  #           if query_seek[query_count] == "Chars" :
  #             passing = aux.handle_char(query_answer, self.alphabet + '0')
  #           if not passing :
  #             query_answer = ''
  #         else :
  #           query_answer += event.unicode
  #       if passing :
  #         query_answers.append(query_answer)
  #         query_answer = ''
  #         query_count += 1
  #         passing = False
  #       if query_count >= len(query) :
  #         quizzing = False
  #       pg.display.update()
  #   for i in range(4) :
  #     self.cells[hub_cage[i]].in_hub = True
      
  #     self.cells[hub_cage[i]].chosen_status = False
  #   self.gates.append([query_answers[0],gate_cage])
    

  # def clear_lines(self) :
  #   self.current_renban = []
  #   self.current_thermo = []
  #   self.current_arrow = []
  #   self.current_whisper = []
  #   self.current_zipper = []

 

  # def kakuro_input(self, cell_index, window) :
  #   query_count = 0
  #   query = ["Kakuro Down: ", "Kakuro Right: "]
  #   query_seek = ["Int", "Int"]
  #   query_answer = ''
  #   query_answers = []
  #   passing = False
  #   quizzing = True
  #   while quizzing:
  #     pg.draw.rect(window, 
  #                    k.YELLOW, 
  #                    pg.Rect(k.INQUIRY_X, 
  #                            k.INQUIRY_Y,
  #                            k.WINDOW_WIDTH - 2 * k.MARGIN, 
  #                            k.TEXT_FONT_SIZE * 5))
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
  #     for i in range(query_count) :
  #       text = font.render(query[i] + query_answers[i], True, k.BLACK)
  #       window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
  #     text = font.render(query[query_count] + query_answer, True, k.BLACK)
  #     window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
  #     for event in pg.event.get() :
  #       if event.type == pg.QUIT :
  #         quizzing = False
  #         self.running = False
  #       elif event.type == pg.KEYDOWN :
  #         if event.key == pg.K_ESCAPE :
  #           quizzing = False
  #           self.running = False
  #         elif event.key == pg.K_BACKSPACE :
  #           query_answer = query_answer[:-1]
  #         elif event.key == pg.K_RETURN :
  #           if query_seek[query_count] == "Int" :
  #             passing = aux.handle_int(query_answer, 0, 45)
  #           if not passing :
  #             query_answer = ''
  #         else :
  #           query_answer += event.unicode
  #       if passing :
  #         query_answers.append(query_answer)
  #         query_answer = ''
  #         query_count += 1
  #         passing = False
  #       if query_count >= len(query) :
  #         quizzing = False
  #       pg.display.update()
  #   self.cells[cell_index].kakuro_sign = True
  #   self.cells[cell_index].kakuro_values = [query_answers[0], query_answers[1]]

  # # scoring

  # def report(self) :
  #   return (' - ' + self.report_score() + ' - ' + '{0:.3f}'.format(self.update_time()) + ' seconds')

  # def update_score(self) :
  #   self.score_max = self.calculate_max_score()
  #   self.score_solve = self.count_forbiddens() + self.count_determineds()
    
  # def calculate_max_score(self) :  
  #   return (self.row_count * self.col_count - self.void_count) * (1 + len(self.alphabet) - 1)

  # def report_score(self) :
  #   self.update_score()
  #   return 'Score: ' + str(self.score_solve) + ' of ' + str(self.score_max)

  # def count_forbiddens(self) :
  #   total = 0
  #   for cell in self.cells :
  #     total += len(cell.forbidden)
  #   return total
  
  # def count_determineds(self) :
  #   total = 0
  #   for cell in self.cells :
  #     if (cell.status == CellStatus.GUESSED or cell.status == CellStatus.SET) :
  #       total += 1 
  #   return total

  # def update_time(self) :
  #   self.play_duration = time.time() - self.solve_start_time
  #   return self.play_duration

  # # admin

  

  # def clear_chosen(self) :
  #   for cell in self.cells :
  #     cell.chosen_status = False

  # def hint(self) :
  #   self.check()
  #   for solution in self.solves[:] :
  #     if self.cells[solution].status == CellStatus.ERROR :
  #       self.cells[solution].highlight_status = True
  #       return False
  #   for solution in self.solves[:] :
  #     if self.cells[solution].status == CellStatus.UNKNOWN or self.cells[solution].status == CellStatus.PENCILLED :
  #       self.cells[solution].highlight_status = True
  #       return True
      
  # def check(self) :
  #   if self.solution :
  #     for solution in self.solves[:] :
  #       if self.cells[solution].status == CellStatus.GUESSED :
  #         if self.cells[solution].guess != self.cells[solution].solution :
  #           self.cells[solution].status = CellStatus.ERROR
  #           self.cells[solution].choose_colour()
  #   else :
  #     print('Need to implement logical check for unsolved puzzles')
  #     print('Currently just checking against partial solve')
  #     for solution in self.solves[:] :
  #       if self.cells[solution].status == CellStatus.GUESSED :
  #         if self.cells[solution].guess != self.cells[solution].solution :
  #           self.cells[solution].status = CellStatus.ERROR
  #           self.cells[solution].choose_colour()
  
  # def brute_force_solve(self) :
  #   pass

  # def refresh_allows(self) :
  #   for cell in self.cells :
  #     if cell.status == CellStatus.SET or cell.status == CellStatus.GUESSED :
  #       cell.forbidden = self.alphabet[:]
  #       cell.forbidden.remove(cell.guess)
  #       cell.allowed = []        
  #       cell.allowed.append(cell.guess)
  #     else :
  #       cell.allowed = self.alphabet[:]
  #       cell.forbidden = []
  #       self.prune_in(cell)

  # def embed_givens(self, verbose = False ) :
  #   # For puzzle givens, banish all other values from allowed to forbidden
  #   if verbose :
  #     self.log.append('Embed givens' + self.report())
  #   for cell in self.cells :
  #     if cell.status == CellStatus.SET:
  #       banish_list = cell.champion(cell.solution)
  #       if verbose :
  #           log_text = 'Cell: ' + str(cell.index) + ' - Set: ' + str(cell.solution)
  #           if len(banish_list) > 0:
  #             log_text += ' - Banish: ' + ', '.join(x for x in banish_list)
  #             log_text += self.report()
  #           self.log.append(log_text)
    
        

  
  
if __name__ == "__main__" :
  pass
