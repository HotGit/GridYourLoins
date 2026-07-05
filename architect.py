import pygame as pg
import konstants as k
import string
import auxiliary as aux
import json
import puzzle as puz
import game as g


class Architect() :
  def __init__(self) :
    self.window = None
    self.puzzle = None
    self.game = None
    self.choosing_universals = True
    self.trouble = False
    # self.detailing_puzzle = False
    

  def build(self) :
    # pg.init()
    self.window = pg.display.set_mode([k.WINDOW_WIDTH,k.WINDOW_HEIGHT])
    pg.display.set_caption(k.WINDOW_CAPTION)
    font = pg.font.Font(pg.font.match_font(k.FONT, bold=True), k.TEXT_FONT_SIZE)
    

    setting_phase = ["Set Main Parameters", "Set Constraints", "Set Alphabet", "Set Rules Text"] #, "Set Palette"]
    setting_phase_index = 0

    # main parameters
    
    queries = ["Puzzle Name: ", "Total Rows [9]:", "Top Frame [0]:", "Bottom Frame [0]:", "Total Columns [9]:", "Left Frame [0]:", "Right Frame [0]:" ]
    query_index = 0
    query_count = len(queries)
    query_seek_type = ["any", "int", "int", "int", "int", "int", "int"]
    query_default = ['Puzzle', '9', '0', '0', '9', '0', '0']
    query_answer = ''
    query_answers = []

    # universal constraints
    constraints = ['Unique Row Constraint',
                   'Unique Column Constraint',
                   'Unique Box Constraint',
                   'Main Diagonal Constraint',
                   'Near Diagonal Constraint',
                   'King Constraint',
                   'Knight Constraint',
                   'Bishop Constraint',
                  ]
    constraint_count = len(constraints)
    constraint_toggles = [False] * constraint_count
    constraint_alpha_indices = list(string.ascii_lowercase)[0:constraint_count]

    alphabet = []

    rules = ''

    # palette = []

    passing = False
    trouble = False

    
    while self.choosing_universals:

      self.window.fill(k.BLACK)
      
      for i in range(query_index) :
        text = font.render(queries[i] + query_answers[i], True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * i))
      
      if setting_phase[setting_phase_index] == "Set Main Parameters" :    
        text = font.render(queries[query_index] + query_answer, True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * query_index))

      elif setting_phase[setting_phase_index] == "Set Constraints" :
        text = font.render('Hit ENTER to proceed', True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * (query_count + 2)))
        for i in range(constraint_count) :
          constraint_colour = k.PICKED_COLOUR if constraint_toggles[i] else k.TEXT_COLOUR
          text = font.render(constraint_alpha_indices[i] +') ' + constraints[i], True, constraint_colour)
          self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * (query_count + 4 + i)))
        
      elif setting_phase[setting_phase_index] == "Set Alphabet" :
        text = font.render('Hit characters to toggle inclusion/exclusion. Numbers, capital letters, and period are valid. ENTER to proceed', True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN+ k.TEXT_FONT_SIZE * (query_count + 2)))
        text = font.render(': will clear alphabet and set binary alphabet as ( . , 0). First designates is known empty cell, the second affirms a positive entry', True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN+ k.TEXT_FONT_SIZE * (query_count + 4)))
        text = font.render('Answer Alphabet: ' + ', '.join(x for x in alphabet), True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * (query_count + 6)))

      elif setting_phase[setting_phase_index] == "Set Rules Text" :
        text = font.render('Hit ENTER to proceed', True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * (query_count + 2)))
        text = font.render('Additional text: ' + rules, True, k.TEXT_COLOUR)
        self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * (query_count + 4)))
      # elif setting_phase[setting_phase_index] == "Set Palette" :
      #   text = font.render('Hit ENTER to proceed', True, k.TEXT_COLOUR)
      #   self.window.blit(text,(k.MARGIN,k.MARGIN + k.TEXT_FONT_SIZE * 5))        

      for event in pg.event.get() :
        if event.type == pg.QUIT :
            self.choosing_universals = False
            self.trouble = True
        elif event.type == pg.KEYDOWN :
          if event.key == pg.K_ESCAPE :
            self.choosing_universals = False
            self.trouble = True
          else :
            key_struck = event.unicode 

            if setting_phase[setting_phase_index] == "Set Main Parameters" :  
              if event.key == pg.K_BACKSPACE :
                if query_answer != '' :
                  query_answer = query_answer[:-1]
              elif event.key == pg.K_RETURN :
                if query_answer == '' :
                  query_answer = query_default[query_index]
                  passing = True
                elif query_seek_type[query_index] == "any" :
                  passing = aux.handle_any(query_answer)
                elif query_seek_type[query_index] == "int" :
                  passing = aux.handle_int(query_answer)
                elif query_seek_type[query_index] == "yn" :
                  passing = aux.handle_yn(query_answer)
                if not passing :
                  query_answer = ''
              else :
                query_answer += key_struck

            elif setting_phase[setting_phase_index] == "Set Constraints" :
                if event.key == pg.K_RETURN :  
                  setting_phase_index += 1
                if key_struck in constraint_alpha_indices  :
                  index = constraint_alpha_indices.index(key_struck)
                  constraint_toggles[index] = not constraint_toggles[index]

            elif setting_phase[setting_phase_index] == "Set Alphabet" :
              if event.key == pg.K_RETURN :
                setting_phase_index += 1
              elif key_struck == ":" :
                alphabet = ['.', '0']  
              else :  
                if key_struck in alphabet  :
                  alphabet.remove(key_struck)
                elif key_struck in k.SYMBOL_UNIVERSE :
                  alphabet.append(key_struck)
                  alphabet.sort()
          
            elif setting_phase[setting_phase_index] == "Set Rules Text" :
              if event.key == pg.K_BACKSPACE :
                if rules != '' :
                  rules = rules[:-1]
              elif event.key == pg.K_RETURN :
                setting_phase_index += 1
              else :
                rules += key_struck

            # elif setting_phase[setting_phase_index] == "Set Palette" :
            #   # Need to implement palette 
            #   self.choosing_universals = False  

      if setting_phase_index >= len(setting_phase) :
        break

      if setting_phase[setting_phase_index] == "Set Main Parameters" :  
        if passing :
          query_answers.append(query_answer)
          query_answer = ''
          query_index += 1
          passing = False
        if query_index >= query_count :
          puzzle_title = query_answers[0]
          row_count = int(query_answers[1])
          t_frame = int(query_answers[2])
          b_frame = int(query_answers[3])
          col_count = int(query_answers[4])
          l_frame = int(query_answers[5])
          r_frame = int(query_answers[6])
          # some fancy alphabet constraining
                # if game_index == 2 or game_index == 3 : 
                #   # battle or picross 
                #   alphabet = ['*', '-']
                # elif game_index == 1 :  
                #   # kakuro
                #   for i in range(0, min(9,max(row_count, col_count))):
                #     alphabet.append(k.SYMBOL_UNIVERSE[i])
                # else :
          for i in range(0, max(row_count, col_count)): 
            alphabet.append(k.SYMBOL_UNIVERSE[i])
          setting_phase_index += 1

      pg.display.update()

    pg.display.quit()  

    if self.trouble :
      return False
    
    puzzle_constraints = [c[0] for c in zip(constraints, constraint_toggles) if c[1]]

    puzzle_dict = {}
    puzzle_dict['title'] = puzzle_title
    puzzle_dict['rows'] = row_count
    puzzle_dict['t_frame'] = t_frame
    puzzle_dict['b_frame'] = b_frame
    puzzle_dict['cols'] = col_count
    puzzle_dict['l_frame'] = l_frame
    puzzle_dict['r_frame'] = r_frame
    puzzle_dict['constraints'] = puzzle_constraints
    puzzle_dict['alphabet'] = alphabet
    puzzle_dict['rules'] = rules


    print(f'Foundation: {puzzle_dict}')
    print(f'Architect has created puzzle foundation. Seeking interior decoration.')
    self.puzzle = puz.Puzzle(puzzle_dict) 
    self.game = g.Game(self.puzzle, 'architect phase')
    self.puzzle = self.game.run()


    # # puzzle_JSON_string = json.dumps(puzzle_dict)
    # 
    # 
    # 
    #

    return True
  #     print('In architect game')
  #     self.game.running = False
  # #  game.puzzle_create()
  #  game.puzzle_load()
  #  game.puzzle_cpu_solve()
  #  game.puzzle_play()
  #  game.reset()
  # pg.quit()

  # def save(self) :  
  #   # ensure immutability
  #   self.puzzle.lockdown()
  #   self.puzzle.save()

     