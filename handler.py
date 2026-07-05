
import konstants as k
import pygame as pg
from cell import CellStatus 
# import string
# import auxiliary as aux
# import json
# import puzzle as puz
# import game as g


class Handler() :
  def __init__(self, window, puzzle) :
    self.w = window
    self.p = puzzle
    

  def update(self) :
    self.p.instruction[0] = self.p.title
    self.p.instruction[1] = 'Input mode: ' + ['Normal', 'Pencilling', 'Corner Pencillng'][self.p.entry_mode]
    self.p.instruction[3] = '[ESC] quit   [DEL] purge   [#] save   [.] debug toggle  [?] error check'
    self.p.instruction[4] = 'Arrow keys move about the grid'
    self.p.instruction[5] = '[SPACE] choose cell [n] nomino [v] void [m] mine'
    self.p.instruction[6] = '[p] pencil-mode   [o] all pencil cell    [@] all pencil puzzle '
    self.p.instruction[8] = '[m] mark [,] change mark colour [<] change style [>] clear mark'
    self.p.instruction[9] = ''
    self.p.instruction[10] = '[z] all reveal [x] reveal [c] check [v] void'
    self.p.instruction[11] =  'Inky Pinky Ponky'

    return True


  def inquiry(self, queries, window) :
    query_count = 0
    query = [x[0] for x in queries]
    query_seek = [x[1] for x in queries]
    query_constraint = [x[2] for x in queries]
    query_answer = ''
    query_answers = []
    passing = False
    quizzing = True
    while quizzing:
      pg.draw.rect(window, 
                    k.YELLOW, 
                    pg.Rect(k.INQUIRY_X, 
                             k.INQUIRY_Y,
                             k.WINDOW_WIDTH - 2 * k.MARGIN, 
                             k.TEXT_FONT_SIZE * 5))
      font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
      for i in range(query_count) :
        text = font.render(query[i] + query_answers[i], True, k.BLACK)
        window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * i))
      text = font.render(query[query_count] + query_answer, True, k.BLACK)
      window.blit(text,(k.INQUIRY_X,k.INQUIRY_Y + k.TEXT_FONT_SIZE * query_count))
      if query_seek[query_count] == "output" :
        query_answers.append('')
        query_count += 1
        pg.display.update()
      for event in pg.event.get() :
        if event.type == pg.KEYDOWN :
          if event.key == pg.K_ESCAPE :
            query_answers = []
            quizzing = False    
          elif event.key == pg.K_BACKSPACE :
            query_answer = query_answer[:-1]
          elif event.key == pg.K_RETURN :
            if query_seek[query_count] == "int" :
              try :
                bottom = query_constraint[query_count][0]
              except :
                bottom = 0
              try :
                top = query_constraint[query_count][1]
              except :
                top = 1000  
              passing = aux.handle_int(query_answer, bottom, top)
            elif query_seek[query_count] == "any" :
              passing = aux.handle_any(query_answer)
            elif query_seek[query_count] == 'char' :
              passing = aux.handle_char(query_answer, query_constraint[query_count])
            elif query_seek[query_count] == 'str' :
              passing = aux.handle_char(query_answer, query_constraint[query_count])
            if not passing :
              query_answer = ''
          else :
            query_answer += event.unicode
        if passing :
          query_answers.append(query_answer)
          query_answer = ''
          query_count += 1
          passing = False
        if query_count >= len(query) :
          quizzing = False
        pg.display.update()
    print(f'Query answers {query_answers}')
    return query_answers  



  def handle(self) :

    mouseX, mouseY = pg.mouse.get_pos()
    if self.p.mouse_live :
      on_cell = False
      for cell in self.p.cells :
        if mouseX > cell.x and mouseX < (cell.x + self.p.c_size) and mouseY > cell.y and mouseY < (cell.y + self.p.c_size) :
          self.p.live_index = cell.hover_cell()
          on_cell = True
        else :
          cell.unhover_cell()
      if not on_cell :
        self.p.live_index = None
    else :
      for cell in self.p.cells :
        if cell.index == self.p.live_index :
          cell.hover_cell()
        else :
          cell.unhover_cell()


      



    for event in pg.event.get() :
      if event.type == pg.QUIT :
        return False, True
      if event.type == pg.MOUSEMOTION :
        self.p.mouse_live = True
      if event.type == pg.MOUSEBUTTONUP :
        # choosing cells
        self.p.mouse_live = True
        if self.p.live_index is not None :
          if self.p.cells[self.p.live_index].chosen :
            self.p.chosen.remove(self.p.live_index)  
          else :
            self.p.chosen.append(self.p.live_index)
          self.p.cells[self.p.live_index].chosen = not self.p.cells[self.p.live_index].chosen


      if event.type == pg.KEYDOWN :
        key_entry = event.unicode
        if event.key == pg.K_ESCAPE :
          return False, True

        elif event.key == pg.K_HASH :
          return False, False # playing, trouble
          

        elif key_entry == "." :
          self.p.debug = not self.p.debug

        elif (event.key == pg.K_DELETE or event.key == pg.K_BACKSPACE) :
          self.p.clear_all_status()
          for cell in self.p.cells :
            if cell.hover :
              if cell.status == CellStatus.ENTERED :
                value = cell.entry
                if cell.rubout() :
                  try : 
                    self.p.entries.remove([cell.index, value])
                    self.p.entry_count -= 1
                  except :
                    print('Warning: Deleted item was not in entry list.')
              elif cell.status == CellStatus.PENCILLED :
                # pencilled cells will always be mutable
                cell.rubout()

        
      


        elif key_entry == 'o' :
          self.p.needs_checkup = True

        elif event.key == pg.K_SPACE :
          if self.p.cells[self.p.live_index].chosen :
            self.p.chosen.remove(self.p.live_index)  
          else :
            self.p.chosen.append(self.p.live_index)
          self.p.cells[self.p.live_index].chosen = not self.p.cells[self.p.live_index].chosen
          

        elif key_entry == 'n' :
          members = self.p.chosen[:]
          member_count = len(members)
          
          

        elif (event.key == pg.K_UP or event.key == pg.K_RIGHT or
              event.key == pg.K_DOWN or event.key == pg.K_LEFT) :
          self.p.mouse_live = False
          if self.p.live_index == None :
            self.p.live_index = 0
          else :
            if event.key == pg.K_UP :
              self.p.live_index = (self.p.live_index - self.p.col_count) % self.p.cell_count
            elif event.key == pg.K_DOWN :
              self.p.live_index = (self.p.live_index + self.p.col_count) % self.p.cell_count
            elif event.key == pg.K_RIGHT :
              self.p.live_index = (-1 if (self.p.live_index + 1) % self.p.col_count == 0 else 0) * self.p.col_count + self.p.live_index + 1
            elif event.key == pg.K_LEFT :
              self.p.live_index = (1 if self.p.live_index % self.p.col_count == 0 else 0) * self.p.col_count + self.p.live_index - 1



      

        elif event.key == pg.K_p :  
        # pencil mode
          self.p.entry_mode = (self.p.entry_mode + 1) % 3
          if self.p.entry_mode == 0 :
            self.p.background = k.PUZZLE_BG_COLOUR
          elif self.p.entry_mode == 1 : 
            self.p.background = k.PENCIL_BG_COLOUR
          elif self.p.entry_mode == 2 :   
            self.p.background = k.CORNER_PENCIL_BG_COLOUR  



        elif key_entry == 'o':
        # all pencils in cell
          self.p.clear_all_highlight()
          for cell in self.p.cells :
            if cell.hover :
              if cell.status == CellStatus.VIRGIN or cell.status == CellStatus.PENCILLED :
                cell.status = CellStatus.PENCILLED
                cell.pencils = cell.alphabet[:]
        
        elif key_entry == '@' :
        # all pencils in all cells  
          self.p.clear_all_status()
          for cell in self.p.cells :
            if cell.status == CellStatus.VIRGIN or cell.status == CellStatus.PENCILLED :
              cell.status = CellStatus.PENCILLED
              cell.pencils = cell.alphabet[:]


       
        elif key_entry == 'm' :
        # mark toggle or augment 
          for cell in self.p.cells :
            if cell.hover :
              new_marks = []
              clash = False
              for mark in cell.marks :
                if mark['style'] == k.MARKSTYLE[self.p.mark_style_index] :
                  clash = True
                  if not mark['mutability'] :  # Immutable?
                    new_marks.append(mark)
                  elif mark['colour'] == self.p.palette[self.p.mark_colour_index] :
                    pass
                  else :
                    mark['colour'] = self.p.palette[self.p.mark_colour_index]
                    new_marks.append(mark)
                else :
                  new_marks.append(mark)
              if not clash :
                new_marks.append({
                  'style':  k.MARKSTYLE[self.p.mark_style_index], 
                  'colour': self.p.palette[self.p.mark_colour_index], 
                  'mutability': True})
              cell.marks = new_marks[:]  




        elif key_entry == ',' :
        # mark colour
          self.p.mark_colour_index = (self.p.mark_colour_index + 1) % self.p.mark_colour_limit

        elif key_entry == '<' :
        # mark style
          self.p.mark_style_index = (self.p.mark_style_index + 1) % self.p.mark_style_limit
        
        elif key_entry == '>' :
          for cell in self.p.cells :
            if cell.hover :
              immutable_marks = []
              for mark in cell.marks :
                if not mark['mutability'] :
                  immutable_marks.append(mark)
              cell.marks = immutable_marks[:]


  #       
  #           gate_cage = self.make_cage()
  #           if self.is_pair(gate_cage) :
  #             self.gate_input(gate_cage, window)  
  #       if mode == 'solving' :
  #         # toggle/mark cell to aid in deduction
  #         self.clear_highlight()
  #         for cell in self.cells :
  #           if cell.hover_status :
  #             if cell.mark_status and cell.mark_colour == self.mark_colour :
  #               cell.mark_status = False
  #             else :
  #               cell.mark_status = True
  #               cell.mark_colour = self.mark_colour






        else :
        
          if key_entry in self.p.alphabet :
            if self.p.entry_mode == 0 :
              for cell in self.p.cells :
                if cell.hover :
                  if cell.set(key_entry) :
                    if cell.index in [x[0] for x in self.p.entries] :
                      self.p.entries = [x for x in self.p.entries[:] if x[0] != cell.index ]
                      self.p.entry_count -= 1
                    self.p.entries.append([cell.index, key_entry])
                    self.p.entry_count += 1
            else :
              for cell in self.p.cells :
                if cell.hover :
                  cell.pencil(key_entry, self.p.entry_mode)
  



      #          #   if event.key == pg.K_SEMICOLON :
      #     self.playing = False
      #     # self.resetting = True
      # self.playing = self.playing and self.puzzle.event(window, event)
   
    return True, False


'''



     def event(self, window, event) :
    
    
      
    
    if event.type == pg.KEYDOWN :   

       

      
        

      

      
      

  #     elif event.key == pg.K_a :
  #       if mode == 'setting' :
  #         # change feature colour
  #         if self.sudoku :
  #           self.mark_index = (self.mark_index + 1) % k.MARKCOLOUR_LIMIT
  #           self.mark_colour = k.MARKCOLOUR[self.mark_index]
  #       if mode == 'solving' :
  #         # undo guess
  #         self.clear_highlight()
  #         if self.guess_count > 0 :
  #           last_guess = self.guesses[-1]
  #           self.cells[last_guess].guess = None
  #           self.cells[last_guess].status = CellStatus.UNKNOWN
  #           self.cells[last_guess].allowed = self.alphabet[:]
  #           self.cells[last_guess].forbidden = []
  #           self.guess_count -=1 
  #           self.guesses = self.guesses[:-1]

      elif event.key == pg.K_b :
        self.clear_all_highlight()
        self.clear_all_error()
        members = []
        for cell in self.cells :
          if cell.chosen_status :
            members.append(cell.index)
        print(f'Building a nomino with {members}')    
        if len(members) > 1 :

          # nomino flavour  
          result = self.inquiry([['Creating nomino', 'output', None],
                                 ['Flavour - [r]amp [z]ipper ? ', 'char', ['r']]], 
                                  self.window)
          
          # specific nomino parameters
          if result != [] :
            # ramp
            if result[1] == 'r' and len(members) == 2 :
              result = self.inquiry([['Creating ramp', 'output', None],
                                      [f'Lower cell ({members[0]},{members[1]}) : ', 'str', [str(x) for x in members]]],
                                      self.window)
              lower_cell = int(result[1])
              upper_cell = [x for x in members if x != lower_cell][0]
              ramp = Ramp(members, lower_cell, upper_cell)
              self.nominoes.append(ramp)
              


          self.clear_all_chosen()    


  #               chosen_index = cell.index
  #           if self.current_zipper == [] :
  #             self.clear_lines()
  #             self.current_zipper.append(zipper_index)
  #           elif self.current_zipper[-1] == zipper_index :
  #             self.zippers.append(self.current_zipper[:])
  #             self.clear_lines()
  #           elif zipper_index in self.cells[self.current_zipper[-1]].king_neighbours  :
  #             self.current_zipper.append(zipper_index)
            
  #     elif event.key == pg.K_b :
  #       if mode == 'setting' :
  #         # toggle flag in cell 
  #         if self.sudoku :
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               if cell.flag_status and cell.flag_colour == self.mark_colour :
  #                 cell.flag_status = False
  #               else :
  #                 cell.flag_status = True
  #                 cell.flag_colour = self.mark_colour 
        
  #     elif event.key == pg.K_c :
  #       if mode == 'setting' :
  #         if self.sudoku :
  #           # toggle pointer in cell
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               if cell.pointer_status and cell.pointer_colour == self.mark_colour :
  #                 cell.pointer_status = False
  #               else :
  #                 cell.pointer_status = True
  #                 cell.pointer_colour = self.mark_colour
  #                 cell.pointer_orient = 0
  #         if self.kakuro :
  #           # setting for kakuro
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               cell.status = CellStatus.VOID
  #               self.kakuro_input(cell.index, window)
  #       # check answer during solve
  #       if mode == 'solving' :
  #         self.clear_highlight()
  #         self.check()     

  #     elif event.key == pg.K_d :
  #       if mode == 'setting' :
  #         if self.sudoku :
  #           # rotate pointer
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               if cell.pointer_status:
  #                 cell.pointer_orient = (cell.pointer_orient + 1 ) % 8

  #     elif event.key == pg.K_e :
  #       if mode == 'setting' :
  #         if self.sudoku :
  #           # mine input  
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               if not cell.mine_status and cell.status == CellStatus.VIRGIN :
  #                 cell.mine_status = True
  #                 self.mine_input(cell.index, window)
  #               else :
  #                 cell.mine_status = False
        
  #     elif event.key == pg.K_f :
  #       pass  
        

  #     elif event.key == pg.K_g :
  #       pass
        

  #     elif event.key == pg.K_h :
  #       if mode == 'solving' :
  #         # highlight hint square (available in solving)
  #         self.clear_highlight()
  #         self.hint()

     

  #     elif event.key == pg.K_j :
  #       if mode == 'setting' :
  #         if self.sudoku :
  #           # set void
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               if cell.status == CellStatus.VOID :
  #                 cell.status = CellStatus.VIRGIN
  #               else :  
  #                 cell.status = CellStatus.VOID
  #                 cell.mine_status = False
  #       if mode == 'solving' :
  #         # clear pencils   
  #         self.clear_highlight()   
  #         for cell in self.cells : 
  #            if cell.hover_status :
  #               if cell.status == CellStatus.PENCILLED :
  #                 cell.status = CellStatus.UNKNOWN
  #                 cell.pencils = []
  #                 cell.corner_pencils = []

  #     elif event.key == pg.K_k :
  #       if mode == 'setting' :
  #         # sum cage setting
  #         if self.sudoku :
  #           sum_cage = self.make_cage()
  #           if self.is_contiguous(sum_cage) :
  #             self.sum_cage_input(sum_cage, window)

  #     elif event.key == pg.K_l :
  #       pass
        
  #   
  #     elif event.key == pg.K_n :
  #       if mode == 'setting' :
  #         # nomino setting
  #         if self.sudoku :
  #           nomino = self.make_cage()
  #           if self.is_contiguous(nomino) :
  #             self.nomino_input(nomino, window)
  #       if mode == 'solving' :
  #         # change mark colour 
  #         self.mark_index = (self.mark_index + 1) % k.MARKCOLOUR_LIMIT
  #         self.mark_colour = k.MARKCOLOUR[self.mark_index]
        
  #     elif event.key == pg.K_o :
  #       if mode == 'setting' :
  #         # hub setting
  #         if self.sudoku :
  #           hub_cage = self.make_cage()
  #           if self.is_quartet(hub_cage) :
  #             self.hub_input(hub_cage, window)  

      
                
     

  #     elif event.key == pg.K_r :
  #       if mode == 'setting' :
  #         # renban setting  
  #         if self.sudoku :  
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               renban_index = cell.index
  #           if self.current_renban == [] :
  #             self.clear_lines()
  #             self.current_renban.append(renban_index)
  #           elif self.current_renban[-1] == renban_index :
  #             self.renbans.append(self.current_renban[:])
  #             self.clear_lines()
  #           elif renban_index in self.cells[self.current_renban[-1]].king_neighbours  :
  #             self.current_renban.append(renban_index)    

  #     elif event.key == pg.K_t :
  #       if mode == 'setting' :
  #         # thermo input
  #         if self.sudoku : 
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               thermo_index = cell.index
  #           if self.current_thermo == [] :
  #             self.clear_lines()
  #             self.current_thermo.append(thermo_index)
  #           elif self.current_thermo[-1] == thermo_index :
  #             self.thermos.append(self.current_thermo[:])
  #             self.clear_lines()
  #           elif thermo_index in self.cells[self.current_thermo[-1]].king_neighbours  :
  #             self.current_thermo.append(thermo_index)

  #     elif event.key == pg.K_u :
  #       pass

  #     elif event.key == pg.K_v :
  #       if mode == 'setting' :
  #         # arrow input
  #         if self.sudoku : 
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               arrow_index = cell.index
  #           if self.current_arrow == [] :
  #             self.clear_lines()
  #             self.current_arrow.append(arrow_index)
  #           elif self.current_arrow[-1] == arrow_index :
  #             self.arrows.append(self.current_arrow[:])
  #             self.clear_lines()
  #           elif arrow_index in self.cells[self.current_arrow[-1]].king_neighbours  :
  #             self.current_arrow.append(arrow_index)  
  #       if mode == 'solving' :
  #         # toggle void cell      
  #         self.clear_highlight()
  #         for cell in self.cells :
  #           if cell.hover_status :
  #             cell.pencils = []
  #             cell.corner_pencils = []
  #             cell.guess = None
  #             if cell.status == CellStatus.VOID :
  #               cell.status = CellStatus.UNKNOWN
  #             else :
  #               cell.status = CellStatus.VOID

  #     elif event.key == pg.K_w :
  #       if mode == 'setting' :
  #         # whisper input
  #         if self.sudoku : 
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               whisper_index = cell.index
  #           if self.current_whisper == [] :
  #             self.clear_lines()
  #             self.current_whisper.append(whisper_index)
  #           elif self.current_whisper[-1] == whisper_index :
  #             self.whispers.append(self.current_whisper[:])
  #             self.clear_lines()
  #           elif whisper_index in self.cells[self.current_whisper[-1]].king_neighbours  :
  #             self.current_whisper.append(whisper_index)



  #     elif event.key == pg.K_x :
  #       if mode == 'solving' :
  #         # reveal next answer
  #         self.clear_highlight()
  #         self.check()
  #         for solve in self.solves :
  #           if self.cells[solve].status == CellStatus.UNKNOWN or self.cells[solve].status == CellStatus.PENCILLED :
  #             self.cells[solve].guess_cell(self.cells[solve].solution, self.alphabet[:])
  #             self.guesses.append(self.cells[solve].index)
  #             self.guess_count += 1
  #             # self.refresh_allows()
  #             break

      


          # Reveal all answers (that the CPU was able to work out)

  #       if mode == 'solving' :
  #         # reveal all available answers        
  #         self.clear_highlight()
  #         for cell in self.cells :
  #           if cell.status == CellStatus.GUESSED:
  #             self.guesses.remove(cell.index)
  #             self.guess_count -= 1
  #             cell.status = CellStatus.UNKNOWN
  #             cell.guess = None
  #             cell.pencils = [] 
  #             cell.corner_pencils = []
  #           if cell.cpu_solve_status == CellStatus.SOLVED and cell.status != CellStatus.SET:
  #             cell.guess_cell(cell.solution)
  #             cell.status = CellStatus.GUESSED
  #             self.guesses = self.solves
  #             self.guess_count = self.solve_count

      
                

          
           
 
  #         self.clear_highlight()
  #         
  #           for cell in self.cells :
  #             if cell.hover_status :
  #               cell.guess_cell(entry, self.alphabet[:])

  #               
  #                 self.guesses.remove(cell.index)
  #                 self.guess_count -= 1 
  #               self.guesses.append(cell.index)
  #               self.guess_count += 1 
  #         
                      
  '''

  