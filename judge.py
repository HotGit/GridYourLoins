
# import konstants as k
# import string
# import auxiliary as aux
# import json
# import puzzle as puz
# import game as g


class Judge() :
  def __init__(self, puzzle) :
    self.p = puzzle
    
  def adjudicate(self) :


    for cell in self.p.cells :
      cell.error = False
      if cell.entry_mut :
        if cell.entry is not None :
          value_compare = [self.p.cells[x].entry for x in cell.unique_neighbours]
          if cell.entry in value_compare :
            cell.error = True

    # nomino test

    self.p.needs_checkup = False
    return True






#   def build(self) :
#     pg.init()
#     self.window = pg.display.set_mode([k.WINDOW_WIDTH,k.WINDOW_HEIGHT])
#     pg.display.set_caption(k.WINDOW_CAPTION)
#     font = pg.font.Font(pg.font.match_font(k.FONT, bold=True), k.TEXT_FONT_SIZE)
    

#     setting_phase = ["Set Main Parameters", "Set Constraints", "Set Alphabet", "Set Rules Text"] #, "Set Palette"]
#     setting_phase_index = 0

#     # main parameters
    
#     queries = ["Puzzle Name: ", "Total Rows [9]:", "Top Frame [0]:", "Bottom Frame [0]:", "Total Columns [9]:", "Left Frame [0]:", "Right Frame [0]:" ]
#     query_index = 0
#     query_count = len(queries)
#     query_seek_type = ["any", "int", "int", "int", "int", "int", "int"]
#     query_default = ['Puzzle', '9', '0', '0', '9', '0', '9']
#     query_answer = ''
#     query_answers = []

#     # universal constraints
#     constraints = ['Unique Row Constraint',
#                    'Unique Column Constraint',
#                    'Unique Box Constraint',
#                    'Main Diagonal Constraint',
#                    'Near Diagonal Constraint',
#                    'King Constraint',
#                    'Knight Constraint',
#                    'Bishop Constraint',