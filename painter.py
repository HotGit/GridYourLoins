import konstants as k
import pygame as pg
from cell import CellStatus
import math 
# import string
# import auxiliary as aux
# import json
# import puzzle as puz
# import game as g


class Painter() :
  def __init__(self, window, puzzle) :
    self.w = window
    self.p = puzzle

  def render(self) :
    self.w.fill(k.BLACK)
    font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.FONT_SIZE)
    text = font.render(self.p.title, True, k.TEXT_COLOUR)
    self.w.blit(text,(k.MARGIN,k.MARGIN))
    pg.draw.rect(self.w, self.p.background, pg.Rect(k.PUZZLE_X, k.PUZZLE_Y, self.p.width, self.p.height))
    # cell render
    for cell in self.p.cells :
      pg.draw.rect(self.w, cell.choose_colour(), pg.Rect(cell.x, cell.y, self.p.c_size, self.p.c_size))

      if cell.error:
        pg.draw.rect(self.w, k.ERROR_COLOUR, pg.Rect(cell.x - k.ERROR_FRAME_OFFSET, cell.y - k.ERROR_FRAME_OFFSET, self.p.c_size + 2 * k.ERROR_FRAME_OFFSET, self.p.c_size + 2 * k.ERROR_FRAME_OFFSET), k.FRAME_WIDTH)

      if cell.chosen:
        pg.draw.rect(self.w, k.CHOSEN_COLOUR, pg.Rect(cell.x - k.CHOSEN_FRAME_OFFSET, cell.y - k.CHOSEN_FRAME_OFFSET, self.p.c_size + 2 * k.CHOSEN_FRAME_OFFSET, self.p.c_size + 2 * k.CHOSEN_FRAME_OFFSET), k.FRAME_WIDTH)


      if cell.hover :
        pg.draw.rect(self.w, k.HOVER_COLOUR, pg.Rect(cell.x - k.HOVER_FRAME_OFFSET, cell.y - k.HOVER_FRAME_OFFSET, self.p.c_size + 2 * k.HOVER_FRAME_OFFSET, self.p.c_size + 2 * k.HOVER_FRAME_OFFSET), k.FRAME_WIDTH)
    
      for mark in cell.marks :
        # BigSquare
        if mark['style'] == k.MARKSTYLE[0] :
          pg.draw.rect(self.w, mark['colour'], pg.Rect(cell.x, cell.y, self.p.c_size, self.p.c_size))
        elif mark['style'] == k.MARKSTYLE[1] :
          compress = 0.8
          pg.draw.rect(self.w, mark['colour'], pg.Rect(math.floor(cell.centre_x - k.MARK_SCALE / 2 * compress ),
                                                math.floor(cell.centre_y - k.MARK_SCALE / 2 * compress),
                                                k.MARK_SCALE * compress,
                                                k.MARK_SCALE * compress))
        elif mark['style'] == k.MARKSTYLE[2] :
          pg.draw.circle(self.w, mark['colour'], (cell.centre_x, cell.centre_y), math.floor(k.MARK_SCALE / 2))
        elif mark['style'] == k.MARKSTYLE[3] :
          # Arrow code here
          pass


      for nomino in self.p.nominoes :
         if nomino.flavour == 'mine' :
          for member in nomino.members :
            pg.draw.circle(self.w, k.MINE_COLOUR, 
                          (cell.centre_x, cell.centre_y), k.MINE_SIZE, k.MINE_THICKNESS)
            font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.MINE_T_SIZE)
            mine_label = ''
            if nomino.mine_constraint == 'even' :
              mine_label = 'E'
            elif nomino.mine_constraint == 'odd' :
              mine_label = 'O'
            elif nomino.mine_constraint == 'high' :
              mine_label = 'H'
            elif nomino.mine_constraint == 'low' :
              mine_label = 'L'
            text = font.render(mine_label, True, k.MINE_T_COLOUR)
            self.w.blit(text, text.get_rect(center = (cell.centre_x, cell.centre_y)))


      if cell.status == CellStatus.ENTERED :
        font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.FONT_SIZE)
        text = font.render(cell.entry, True, cell.choose_text_colour())
        self.w.blit(text, text.get_rect(center = (cell.centre_x, cell.centre_y)))
      elif cell.status == CellStatus.PENCILLED :  
        font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.MINI_FONT_SIZE)
        texty = ' '.join(x for x in cell.pencils)
        text = font.render(texty, True, k.PENCILLED_TEXT_COLOUR)
        self.w.blit(text,text.get_rect(center = (cell.centre_x, cell.centre_y)))
        texty = ' '.join(x for x in cell.corner_pencils)
        text = font.render(texty, True, k.CORNER_PENCILLED_TEXT_COLOUR)
        self.w.blit(text, (cell.x + self.p.c_size - math.floor(k.MARGIN/3) - 10 * len(cell.corner_pencils),cell.y + math.floor(k.MARGIN/3)))
        font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.FONT_SIZE)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

    # 

    #   if nomino.flavour == 'ramp' :
    #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.GATE_FONT_SIZE)
    #     gate_x = math.floor((self.cells[nomino.members[0]].centre_x + self.cells[nomino.members[1]].centre_x) / 2)
    #     gate_y = math.floor((self.cells[nomino.members[0]].centre_y + self.cells[nomino.members[1]].centre_y) / 2)
    #     pg.draw.circle(window, k.GATE_COLOUR, (gate_x, gate_y), k.GATE_SIZE)
    #     pg.draw.arc(window, k.WHITE, pg.Rect(gate_x - k.GATE_SIZE, gate_y - k.GATE_SIZE, 2 * k.GATE_SIZE, 2 * k.GATE_SIZE), nomino.ramp_arc_start, nomino.ramp_arc_stop, 2)
        


      
    # features
  #   for cell in self.cells :
  #     if cell.flag_status :
  #       pg.draw.rect(window, cell.flag_colour, pg.Rect(math.floor(cell.centre_x - k.FLAG_SQUARE_LENGTH / 2), 
  #                                                       math.floor(cell.centre_y - k.FLAG_SQUARE_LENGTH / 2),
  #                                                       k.FLAG_SQUARE_LENGTH, k.FLAG_SQUARE_LENGTH), k.FLAG_LINE_WIDTH)
  # #     if cell.pointer_status :
  #       point_x = math.floor(k.POINT_LENGTH / 2 * math.cos(cell.pointer_orient * 2 * math.pi / 8))
  #       point_y = math.floor(k.POINT_LENGTH / 2 * math.sin(cell.pointer_orient * 2 * math.pi / 8))
  #       # up position was slighbtly skewed
  #       if cell.pointer_orient == 6 :
  #         point_x = 0
  #         point_y =  - math.floor(k.POINT_LENGTH / 2)
  #       pg.draw.line(window, cell.pointer_colour, (cell.centre_x - point_x, cell.centre_y - point_y ), 
  #                    (cell.centre_x + point_x, cell.centre_y + point_y ), k.POINT_THICKNESS)  
  #       pg.draw.circle(window, cell.pointer_colour, (cell.centre_x + point_x, cell.centre_y + point_y ), k.POINT_HEAD)
  #    
    

  #   # cages
  #   # sum cages
  #   if len(self.sum_cages) > 0 :
  #     for sum_cage in self.sum_cages :
  #       for site in sum_cage[1] :
  #         if (site - self.col_count) not in sum_cage[1] :
  #           pg.draw.line(window, k.SUM_CAGE_COLOUR, 
  #                        (self.cells[site].x + k.SUM_CAGE_OFFSET, 
  #                         self.cells[site].y + k.SUM_CAGE_OFFSET), 
  #                         (self.cells[site].x + k.CELL_WIDTH - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS, 
  #                         self.cells[site].y + k.SUM_CAGE_OFFSET), 
  #                         k.SUM_CAGE_THICKNESS)
  #         if (site + 1) not in sum_cage[1] or (site + 1) % self.col_count == 0 :   
  #           pg.draw.line(window, k.SUM_CAGE_COLOUR, 
  #                       (self.cells[site].x + k.CELL_WIDTH - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS, 
  #                         self.cells[site].y + k.SUM_CAGE_OFFSET), 
  #                       (self.cells[site].x + k.CELL_WIDTH - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS, 
  #                         self.cells[site].y + k.CELL_HEIGHT - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS), 
  #                       k.SUM_CAGE_THICKNESS)
  #         if (site + self.col_count) not in sum_cage[1] :
  #           pg.draw.line(window, k.SUM_CAGE_COLOUR, 
  #                        (self.cells[site].x + k.SUM_CAGE_OFFSET, 
  #                         self.cells[site].y + k.CELL_HEIGHT - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS), 
  #                         (self.cells[site].x + k.CELL_WIDTH - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS, 
  #                          self.cells[site].y + k.CELL_HEIGHT - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS), 
  #                         k.SUM_CAGE_THICKNESS)        
  #         if (site - 1) not in sum_cage[1] or site % self.col_count == 0 :
  #           pg.draw.line(window, k.SUM_CAGE_COLOUR, 
  #                        (self.cells[site].x + k.SUM_CAGE_OFFSET, 
  #                         self.cells[site].y + k.SUM_CAGE_OFFSET), 
  #                         (self.cells[site].x + k.SUM_CAGE_OFFSET, 
  #                          self.cells[site].y + k.CELL_HEIGHT - k.SUM_CAGE_OFFSET - k.SUM_CAGE_THICKNESS), 
  #                         k.SUM_CAGE_THICKNESS)
  #       font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.MINI_FONT_SIZE)
  #       text = font.render(str(sum_cage[0]), True, k.SUM_CAGE_COLOUR)
  #       top_left = min(sum_cage[1])
  #       self.w.blit(text,(self.cells[top_left].x + k.SUM_CAGE_OFFSET + 1, self.cells[top_left].y + k.SUM_CAGE_OFFSET + 1))

  #   # gates
  #   if len(self.gates) > 0 :
  #     font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.GATE_FONT_SIZE)
  #     for gate in self.gates :
  #       gate_x = math.floor((self.cells[gate[0][0]].centre_x + self.cells[gate[0][1]].centre_x) / 2)
  #       gate_y = math.floor((self.cells[gate[0][0]].centre_y + self.cells[gate[0][1]].centre_y) / 2)
  #       pg.draw.circle(window, k.GATE_COLOUR, (gate_x, gate_y), k.GATE_SIZE)
  #       texty = gate[1] + gate[2]
  #       text = font.render(texty, True, k.GATE_FONT_COLOUR)
  #       self.w.blit(text, text.get_rect(center = (gate_x, gate_y)))

  #   # nominos
  #   if len(self.nominos) > 0 :
  #     for nomino in self.nominos :
  #       for site in nomino :
  #         if (site - self.col_count) not in nomino :
  #           pg.draw.line(window, k.NOMINO_COLOUR, 
  #                        (self.cells[site].x + k.NOMINO_OFFSET, 
  #                         self.cells[site].y + k.NOMINO_OFFSET), 
  #                         (self.cells[site].x + k.CELL_WIDTH - k.NOMINO_OFFSET - k.NOMINO_THICKNESS, 
  #                         self.cells[site].y + k.NOMINO_OFFSET), 
  #                         k.NOMINO_THICKNESS)
  #         if (site + 1) not in nomino or (site + 1) % self.col_count == 0 :   
  #           pg.draw.line(window, k.NOMINO_COLOUR, 
  #                       (self.cells[site].x + k.CELL_WIDTH - k.NOMINO_OFFSET - k.NOMINO_THICKNESS, 
  #                         self.cells[site].y + k.NOMINO_OFFSET), 
  #                       (self.cells[site].x + k.CELL_WIDTH - k.NOMINO_OFFSET - k.NOMINO_THICKNESS, 
  #                         self.cells[site].y + k.CELL_HEIGHT - k.NOMINO_OFFSET - k.NOMINO_THICKNESS), 
  #                       k.NOMINO_THICKNESS)
  #         if (site + self.col_count) not in nomino :
  #           pg.draw.line(window, k.NOMINO_COLOUR, 
  #                        (self.cells[site].x + k.NOMINO_OFFSET, 
  #                         self.cells[site].y + k.CELL_HEIGHT - k.NOMINO_OFFSET - k.NOMINO_THICKNESS), 
  #                         (self.cells[site].x + k.CELL_WIDTH - k.NOMINO_OFFSET - k.NOMINO_THICKNESS, 
  #                          self.cells[site].y + k.CELL_HEIGHT - k.NOMINO_OFFSET - k.NOMINO_THICKNESS), 
  #                         k.NOMINO_THICKNESS)        
  #         if (site - 1) not in nomino or site % self.col_count == 0 :
  #           pg.draw.line(window, k.NOMINO_COLOUR, 
  #                        (self.cells[site].x + k.NOMINO_OFFSET, 
  #                         self.cells[site].y + k.NOMINO_OFFSET), 
  #                         (self.cells[site].x + k.NOMINO_OFFSET, 
  #                          self.cells[site].y + k.CELL_HEIGHT - k.NOMINO_OFFSET - k.NOMINO_THICKNESS), 
  #                         k.NOMINO_THICKNESS)

  #   '''
  #     if cell.in_hub :
  #       font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.HUB_FONT_SIZE)
  #       if cell.hubs[1] == True:
  #         hub_x = math.floor((cell.centre_x + self.cells[int(cell.hubs[1])].centre_x) / 2)
  #         hub_y = math.floor((cell.centre_y + self.cells[int(cell.hubs[1])].centre_y) / 2)
  #         pg.draw.circle(window, k.HUB_COLOUR, (hub_x, hub_y), k.HUB_SIZE)
  #         hub_string = ''
  #         for hkey in cell.hub_keys[1] :
  #           hub_string.append(hkey)
  #           hub_string.append(', ')
  #         hub_string = hub_string[:-1]
  #         text = font.render(hub_string, True, k.HUB_FONT_COLOUR_COLOUR)
  #         self.w.blit(text, text.get_rect(center = (hub_x, hub_y))) 
  #   '''


  #   # lines
  #   # renbans
  #   if len(self.current_renban) > 0 :
  #     if len(self.current_renban) == 1 :
  #       pg.draw.circle(window, k.RENBAN_COLOUR, 
  #                    (self.cells[self.current_renban[0]].centre_x, 
  #                     self.cells[self.current_renban[0]].centre_y), k.RENBAN_THICKNESS)
  #     for site in range(len(self.current_renban) - 1) :
  #       pg.draw.line(window, k.RENBAN_COLOUR, 
  #                    (self.cells[self.current_renban[site]].centre_x, 
  #                     self.cells[self.current_renban[site]].centre_y),
  #                    (self.cells[self.current_renban[site+1]].centre_x, 
  #                     self.cells[self.current_renban[site+1]].centre_y), k.NEW_LINE_THICKNESS )
  #   for renban in self.renbans :
  #     for site in range(len(renban) - 1) :
  #       pg.draw.line(window, k.RENBAN_COLOUR, 
  #                    (self.cells[renban[site]].centre_x, 
  #                     self.cells[renban[site]].centre_y),
  #                    (self.cells[renban[site+1]].centre_x, 
  #                     self.cells[renban[site+1]].centre_y), k.RENBAN_THICKNESS )
  #   if len(self.current_thermo) > 0 :
  #     pg.draw.circle(window, k.THERMO_COLOUR, 
  #                    (self.cells[self.current_thermo[0]].centre_x, 
  #                     self.cells[self.current_thermo[0]].centre_y), k.THERMO_CIRCLE_RADIUS, k.THERMO_THICKNESS)  
  #     for site in range(len(self.current_thermo) - 1) :
  #       pg.draw.line(window, k.THERMO_COLOUR,
  #                   (self.cells[self.current_thermo[site]].centre_x, 
  #                    self.cells[self.current_thermo[site]].centre_y),
  #                    (self.cells[self.current_thermo[site+1]].centre_x, 
  #                     self.cells[self.current_thermo[site+1]].centre_y), k.NEW_LINE_THICKNESS )    
  #   for therm in self.thermos :
  #     pg.draw.circle(window, k.THERMO_COLOUR, 
  #                    (self.cells[therm[0]].centre_x, 
  #                     self.cells[therm[0]].centre_y), k.THERMO_CIRCLE_RADIUS, k.THERMO_THICKNESS)
  #     for site in range(len(therm) - 1) :
  #       pg.draw.line(window, k.THERMO_COLOUR, 
  #                    (self.cells[therm[site]].centre_x, 
  #                     self.cells[therm[site]].centre_y),
  #                    (self.cells[therm[site+1]].centre_x, 
  #                     self.cells[therm[site+1]].centre_y), k.THERMO_THICKNESS )
  #   if len(self.current_arrow) > 0 :
  #     pg.draw.circle(window, k.ARROW_COLOUR, 
  #                    (self.cells[self.current_arrow[0]].centre_x, 
  #                     self.cells[self.current_arrow[0]].centre_y), k.ARROW_CIRCLE_RADIUS, k.ARROW_THICKNESS)  
  #     for site in range(len(self.current_arrow) - 1) :
  #       pg.draw.line(window, k.ARROW_COLOUR, 
  #                    (self.cells[self.current_arrow[site]].centre_x, 
  #                     self.cells[self.current_arrow[site]].centre_y),
  #                    (self.cells[self.current_arrow[site+1]].centre_x, 
  #                     self.cells[self.current_arrow[site+1]].centre_y), k.NEW_LINE_THICKNESS )
  #     pg.draw.circle(window, k.ARROW_COLOUR,
  #                    (self.cells[self.current_arrow[-1]].centre_x,
  #                     self.cells[self.current_arrow[-1]].centre_y), k.ARROW_HEAD_RADIUS)    
  #   for arrow in self.arrows :
  #     pg.draw.circle(window, k.ARROW_COLOUR, 
  #                    (self.cells[arrow[0]].centre_x, 
  #                     self.cells[arrow[0]].centre_y), k.ARROW_CIRCLE_RADIUS, k.ARROW_THICKNESS)
  #     for site in range(len(arrow) - 1) :
  #       pg.draw.line(window, k.ARROW_COLOUR, 
  #                    (self.cells[arrow[site]].centre_x, 
  #                     self.cells[arrow[site]].centre_y),
  #                    (self.cells[arrow[site+1]].centre_x, 
  #                     self.cells[arrow[site+1]].centre_y), k.ARROW_THICKNESS)
  #     pg.draw.circle(window, k.ARROW_COLOUR,
  #                    (self.cells[arrow[-1]].centre_x,
  #                     self.cells[arrow[-1]].centre_y), k.ARROW_HEAD_RADIUS)    
  #   if len(self.current_whisper) > 0 :
  #     if len(self.current_whisper) == 1 :
  #       pg.draw.circle(window, k.WHISPER_COLOUR, 
  #                    (self.cells[self.current_whisper[0]].centre_x, 
  #                     self.cells[self.current_whisper[0]].centre_y), k.WHISPER_THICKNESS) 
  #     for site in range(len(self.current_whisper) - 1) :
  #       pg.draw.line(window, k.WHISPER_COLOUR, 
  #                    (self.cells[self.current_whisper[site]].centre_x, 
  #                     self.cells[self.current_whisper[site]].centre_y),
  #                    (self.cells[self.current_whisper[site+1]].centre_x, 
  #                     self.cells[self.current_whisper[site+1]].centre_y), k.NEW_LINE_THICKNESS)    
  #   for whisp in self.whispers :
  #     for site in range(len(whisp) - 1) :
  #       pg.draw.line(window, k.WHISPER_COLOUR, 
  #                    (self.cells[whisp[site]].centre_x, 
  #                     self.cells[whisp[site]].centre_y),
  #                    (self.cells[whisp[site+1]].centre_x, 
  #                     self.cells[whisp[site+1]].centre_y), k.WHISPER_THICKNESS)
  #   if len(self.current_zipper) > 0 :
  #     if len(self.current_zipper) == 1 :
  #       pg.draw.circle(window, k.ZIPPER_COLOUR, 
  #                    (self.cells[self.current_zipper[0]].centre_x, 
  #                     self.cells[self.current_zipper[0]].centre_y), k.ZIPPER_THICKNESS)
  #     for site in range(len(self.current_zipper) - 1) :
  #       pg.draw.line(window, k.ZIPPER_COLOUR, 
  #                    (self.cells[self.current_zipper[site]].centre_x, 
  #                     self.cells[self.current_zipper[site]].centre_y),
  #                    (self.cells[self.current_zipper[site+1]].centre_x, 
  #                     self.cells[self.current_zipper[site+1]].centre_y), k.NEW_LINE_THICKNESS )    
  #   for zip in self.zippers :
  #     for site in range(len(zip) - 1) :
  #       pg.draw.line(window, k.ZIPPER_COLOUR, 
  #                    (self.cells[zip[site]].centre_x, 
  #                     self.cells[zip[site]].centre_y),
  #                    (self.cells[zip[site+1]].centre_x, 
  #                     self.cells[zip[site+1]].centre_y), k.ZIPPER_THICKNESS )
  
#     for cell in self.cells : 
#       if cell.status == CellStatus.VIRGIN:
#         pass
#       
        

  #     elif cell.status == CellStatus.VOID and cell.kakuro_sign :
  #       font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.MINI_FONT_SIZE)
  #       text = font.render(str(cell.kakuro_values[0]) + ' \ ' + str(cell.kakuro_values[1]), True, k.VOIDTCOLOUR)
  #       self.w.blit(text, text.get_rect(center = (cell.centre_x, cell.centre_y)))
    #   

  #     if cell.highlight_status :
  #       pg.draw.rect(window, 
  #                    k.HIGHLIGHTCOLOUR, 
  #                    pg.Rect(cell.x - k.HIGHLIGHT_LINE, 
  #                            cell.y - k.HIGHLIGHT_LINE, 
  #                            k.CELL_WIDTH + 2 * k.HIGHLIGHT_LINE, 
  #                            k.CELL_HEIGHT + 2 * k.HIGHLIGHT_LINE), 
  #                    k.HIGHLIGHT_LINE)
  #     if cell.mark_status :
  #       pg.draw.circle(window,
  #                      cell.mark_colour,
  #                      (cell.x + k.CELL_WIDTH - math.floor(1.5 * k.MARK_SCALE), cell.y + k.CELL_HEIGHT - math.floor(1.5 * k.MARK_SCALE)),
  #                      k.MARK_SCALE,
  #                      k.MARK_SCALE)
  #   # Reference mark colour  
    #pg.draw.circle(self.w,
                    # self.p.palette[self.p.mark_index],
                    # (k.MARGIN, k.WINDOW_HEIGHT - k.MARGIN),
                    # k.MARK_SCALE,
                    # k.MARK_SCALE)
  #   font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)  
  #   text = font.render('Marker', True, k.TCOLOUR)
  #   self.w.blit(text,(k.MARGIN + 2 * k.MARK_SCALE, k.WINDOW_HEIGHT - math.floor(k.MARGIN / 2) - k.TEXT_FONT_SIZE))
#       i
#       if cell.chosen_status :
#         pg.draw.rect(window, k.CHOSEN_COLOUR, pg.Rect(cell.x - k.CHOSEN_FRAME_OFFSET , cell.y - k.CHOSEN_FRAME_OFFSET, k.CELL_WIDTH + 2 * k.CHOSEN_FRAME_OFFSET, k.CELL_HEIGHT + 2 * k.CHOSEN_FRAME_OFFSET), k.FRAME_WIDTH)
#       if cell.error_status :
#         pg.draw.rect(window, k.ERROR_COLOUR, pg.Rect(cell.x - k.ERROR_FRAME_OFFSET , cell.y - k.ERROR_FRAME_OFFSET, k.CELL_WIDTH + 2 * k.ERROR_FRAME_OFFSET, k.CELL_HEIGHT + 2 * k.ERROR_FRAME_OFFSET), k.FRAME_WIDTH)
    if self.p.debug :
      font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
      debug_x = max(2 * k.MARGIN + k.PUZZLE_X + self.p.width, k.DEBUG_X)
      debug_line_counter = 0
      text = font.render('Title: ' + str(self.p.title), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x , k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Rows: ' + str(self.p.row_count), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Top Frame: ' + str(self.p.t_frame), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Bottom Frame: ' + str(self.p.b_frame), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Columns: ' + str(self.p.col_count), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Left Frame: ' + str(self.p.l_frame), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Right Frame: ' + str(self.p.r_frame), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Puzzle Alphabet: ' + ','.join(x for x in self.p.alphabet), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Chosen: ' + ','.join(str(x) for x in self.p.chosen), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1


#       debug_line_counter += 1
#   #     if self.sudoku :
#   #       constraint_string = 'Latin Square, '
#   #       if self.boxes :
#   #         constraint_string += 'Box, '
#   #       if self.main_diagonal :
  #         constraint_string += 'Main Diagonal, '
  #       if self.near_diagonal :
  #         constraint_string += 'Near Diagonal, '
  #       if self.king :
  #         constraint_string += 'King, '
  #       if self.bishop :
  #         constraint_string += 'Bishop, '
  #       if self.knight :
  #         constraint_string += 'Knight, '   
  #       constraint_string = constraint_string[:-2] 
  #       text = font.render('Constraints: ' + constraint_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       feature_string = ''
  #       if self.mine :
  #         feature_string += 'Mine, '
  #       if len(feature_string) == 0 :
  #         feature_string = 'None'
  #       else :
  #         feature_string = feature_string[:-2]
  #       text = font.render('Features: ' + feature_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1

  #       cage_string = ''
  #       if len(self.sum_cages) > 0 :
  #         cage_string += 'Sum Cages, '
  #       if len(self.gates) > 0 :
  #         cage_string += 'Gates, '
  #       if len(self.nominos) > 0 :
  #         cage_string += 'Nominos, '  
  #       if len(self.hubs) > 0 :  
  #         cage_string += 'Hubs, '
  #       if len(cage_string) == 0 :
  #         cage_string = 'None'
  #       else :
  #         cage_string = cage_string[:-2]
  #       text = font.render('Cages: ' + cage_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MAdebug_line_counter += 1RGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1

  #       line_string = ''
  #       if self.renban :
  #         line_string += 'Renbans, '
  #       if self.thermo :
  #         line_string += 'Thermos, '
  #       if self.arrow :
  #         line_string += 'Arrows, '
  #       if self.whisper :
  #         line_string += 'Whispers, '
  #       if self.zipper :
  #         line_string += 'Zippers, '
  #       if len(line_string) == 0 :
  #         line_string = 'None'
  #       else :
  #         line_string = line_string[:-2]
  #       text = font.render('Lines: ' + line_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1

  #     text = font.render('Void count: ' + str(self.void_count), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     debug_line_counter += 1
  #     text = font.render('Givens: ' + ','.join(str(x) for x in self.givens[:15]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     if len(self.givens) > 15 :
  #       text = font.render('              ' + ','.join(str(x) for x in self.givens[15:]), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #     debug_line_counter += 1
  #     if mode == 'solving' :
  #       text = font.render('Solves: ' + ', '.join(str(x) for x in self.solves[:15]), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       if len(self.solves) > 15 :
  #         text = font.render('              ' + ', '.join(str(x) for x in self.solves[15:30]), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       if len(self.solves) > 30 :
  #         text = font.render('              ' + ', '.join(str(x) for x in self.solves[30:45]), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       if len(self.solves) > 45 :
  #         text = font.render('              ' + ', '.join(str(x) for x in self.solves[45:60]), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       if len(self.solves) > 60 :
  #         text = font.render('              ' + ', '.join(str(x) for x in self.solves[60:75]), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       if len(self.solves) > 75 :
  #         text = font.render('              ' + ', '.join(str(x) for x in self.solves[75:]), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       debug_line_counter += 1
  #       texty = 'Solved: ' + str(self.solution) + '  '  
  #       texty += 'Score: ' + str(self.score_cpu_solve) + ' of ' + str(self.score_max)
  #       text = font.render(texty, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1

  #       text = font.render('Solution Count: ' + str(self.solve_count), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       debug_line_counter += 1
  #     text = font.render('Guess Count: ' + str(self.guess_count), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render('Guess Path: ' + ', '.join(str(x) for x in self.guesses[:15]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render(', '.join(str(x) for x in self.guesses[15:30]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render(', '.join(str(x) for x in self.guesses[30:45]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render(', '.join(str(x) for x in self.guesses[45:60]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render(', '.join(str(x) for x in self.guesses[60:75]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render(', '.join(str(x) for x in self.guesses[75:90]), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     debug_line_counter += 2
  #     text = font.render('Cell ' + str(self.live_index) + ':', True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     debug_line_counter += 1
  #     '''
      debug_line_counter += 1
      debug_line_counter += 1
      
      text = font.render('Cell Index: ' + str(self.p.live_index), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      if self.p.live_index is not None :
        text = font.render('NEWS Neighbours: ' + ', '.join(str(x) for x in sorted([y for y in self.p.cells[self.p.live_index].NEWS_neighbours if y is not None])), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('X Neighbours: ' + ', '.join(str(x) for x in sorted([y for y in self.p.cells[self.p.live_index].x_neighbours if y is not None])), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Nearest Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].nearest_neighbours if x is not None), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Column Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].col_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Row Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].row_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Box Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].box_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Diagonal Neighbours '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].diagonal_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Knight Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].knight_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Unique Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].unique_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Box Neighbours: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].box_neighbours), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Marks: '+ ', '.join(str(x) for x in self.p.cells[self.p.live_index].marks), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1

        # if self.p.cells[self.p.live_index].on_main_diagonal[0] :
        #   text = font.render('Main Diagonal \: ' + ', '.join(x for x in self.p.cells[self.p.live_index].main_diagonal_neighbours[0]), True, k.TEXT_COLOUR)
        #   self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        #   debug_line_counter += 1
        # if self.p.cells[self.p.live_index].on_main_diagonal[1] :
        #   text = font.render('Main Diagonal /: ' + ', '.join(x for x in self.p.cells[self.p.live_index].main_diagonal_neighbours[1]), True, k.TEXT_COLOUR)
        #   self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        #   debug_line_counter += 1
        
        # debug_line_counter += 1
        # text = font.render('Allowed: '+ ','.join(x for x in self.p.cells[self.p.live_index].allowed), True, k.TEXT_COLOUR)
        # self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        # debug_line_counter += 1
        # text = font.render('Forbidden: '+ ', '.join(x for x in self.p.cells[self.p.live_index].forbidden), True, k.TEXT_COLOUR)
        # self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        # debug_line_counter += 1


        text = font.render('Entry: ' + str(self.p.cells[self.p.live_index].entry), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Mutable: ' + ('True' if self.p.cells[self.p.live_index].entry_mut else 'False'), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        text = font.render('Status: ' + str(self.p.cells[self.p.live_index].status), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        #text = font.render('Meta: ' + str(self.p.cells[self.p.live_index].meta), True, k.TEXT_COLOUR)
        #self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        #debug_line_counter += 1
        text = font.render('Error: ' + str(self.p.cells[self.p.live_index].error), True, k.TEXT_COLOUR)
        self.w.blit(text,(debug_x, k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
        debug_line_counter += 1
        

      
      debug_line_counter += 1
      text = font.render('Entries: ' + str(self.p.entries), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      #self.w.blit(text,(k.MARGIN, debug_y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Entry count: ' + str(self.p.entry_count), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      #self.w.blit(text,(k.MARGIN, debug_y + debug_line_counter * k.TEXT_FONT_SIZE))

      debug_line_counter += 1
      debug_line_counter += 1
      text = font.render('Mark colour index: ' + str(self.p.mark_colour_index) + ' of ' + str(self.p.mark_colour_limit), True, self.p.palette[self.p.mark_colour_index])
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      text = font.render('Mark style index: ' + str(self.p.mark_style_index) + ' = ' + k.MARKSTYLE[self.p.mark_style_index], True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1
      debug_line_counter += 1
      text = font.render('Live Mouse: ' + str(self.p.mouse_live), True, k.TEXT_COLOUR)
      self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      debug_line_counter += 1


      
  #     
  #     
  #     
      

  #     if self.game == 'Sudoku' :
  #       #cages
  #       sum_cage_string = 'Sum cage: '
  #       sum_cage_string += 'Yes' if self.cells[self.live_index].in_sum_cage else 'No'
  #       sum_cage_string +=  ' (' + (str(self.cells[self.live_index].cage_total) if self.cells[self.live_index].in_sum_cage else 'N/A') + ')'
  #       sum_cage_string += ' (' + ((', '.join(str(x) for x in self.cells[self.live_index].cage_neighbours))
  #                                              if self.cells[self.live_index].in_sum_cage else 'N/A')+ ')'
  #       text = font.render(sum_cage_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       gate_string = 'Gate: '
  #       gate_string += 'Yes' if self.cells[self.live_index].in_gate else 'No'
  #       text = font.render(gate_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       nomino_string = 'Nomino: '
  #       nomino_string += 'Yes' if self.cells[self.live_index].in_nomino else 'No'
  #       text = font.render(nomino_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1

  #       debug_line_counter += 1



  #       # lines
  #       text = font.render('Renban: '+ ('Yes' if self.cells[self.live_index].in_renban else 'No'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1  
  #       text = font.render('In a Thermo: '+ ('Yes' if self.cells[self.live_index].in_thermo else 'No'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       text = font.render('Thermo Bulb: '+ ('Yes' if self.cells[self.live_index].thermo_bulb else 'No'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       text = font.render('Thermo Neighbours: ' + ((', '.join(str(x) for x in self.cells[self.live_index].thermo_neighbours))
  #                                              if self.cells[self.live_index].in_thermo else 'N/A'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       text = font.render('Thermo Down: ' + str(self.cells[self.live_index].thermo_down), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       text = font.render('Thermo Up: ' + str(self.cells[self.live_index].thermo_up), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       debug_line_counter += 1
  #       zipper_string = 'Zipper: '
  #       zipper_string += 'Yes' if self.cells[self.live_index].in_zipper else 'No'
  #       if self.cells[self.live_index].in_zipper :
  #         zipper_string += '  Mid: ' + ('Yes' if self.cells[self.live_index].zipper_middle else 'No')
  #         zipper_string += '  Partner: ' + (str(self.cells[self.live_index].zipper_partner) if self.cells[self.live_index].zipper_partner is not None else 'Solo')
  #       text = font.render(zipper_string, True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       if self.cells[self.live_index].in_zipper :
  #         text = font.render('Zipper Neighbours: ' + ((', '.join(str(x) for x in self.cells[self.live_index].zipper_neighbours))
  #                                              if self.cells[self.live_index].in_zipper else 'N/A'), True, k.TCOLOUR)
  #         self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #         debug_line_counter += 1
  #       debug_line_counter += 1

        
      


  #     if self.game == 'Kakuro' :
  #       text = font.render('Kakuro Signpost: '+ ('Yes' if self.cells[self.live_index].kakuro_sign else 'No'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       text = font.render('Kakuro Values: '+ ((str(self.cells[self.live_index].kakuro_values[0]) + ' (D) & ' + str(self.cells[self.live_index].kakuro_values[1]) + ' (R)') 
  #                                            if (self.cells[self.live_index].kakuro_sign or self.cells[self.live_index].in_kakuro) else 'N/A'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1  
  #       text = font.render('Neighbours: ' + (('[ ' + ', '.join(str(x) for x in self.cells[self.live_index].kakuro_neighbours[0]) +
  #                                                  ' ], [ ' + ', '.join(str(x) for x in self.cells[self.live_index].kakuro_neighbours[1]) + ' ]')
  #                                              if self.cells[self.live_index].in_kakuro else 'N/A'), True, k.TCOLOUR)
  #       self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #       debug_line_counter += 1
  #       debug_line_counter += 1


  #     '''
      
      # debug_line_counter += 1
      # text = font.render('Guess: ' + (self.cells[self.live_index].guess if self.cells[self.live_index].guess is not None else ''), True, k.TCOLOUR)
      # self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
      # debug_line_counter += 1
    #   debug_line_counter += 1
    #   debug_line_counter += 1
    #   
    #   
    #   debug_line_counter += 1
    #   debug_line_counter += 1
    #   debug_line_counter += 1
      

    #   debug_line_counter += 1
    #   text = font.render('Score: ' + str(self.score), True, k.TEXT_COLOUR)
    #   self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
    #   debug_line_counter += 1
    #   text = font.render('Max Score: ' + str(self.score_max), True, k.TEXT_COLOUR)
    #   self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
    #   debug_line_counter += 1

      # text = font.render('Solved: ' + ('Yes' if self.cells[self.live_index].cpu_solve_status == CellStatus.SOLVED else 'No'), True, k.TCOLOUR)
      # self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
      #######################
      # below the puzzle
    #   ########################
    #   debug_y = 2 * k.MARGIN + k.PUZZLE_Y + self.height
    #   debug_line_counter = 0
    #   text = font.render('Solution: ' + str(self.solution), True, k.TEXT_COLOUR)
    #   self.w.blit(text,(k.MARGIN, debug_y + debug_line_counter * k.TEXT_FONT_SIZE))
    #   debug_line_counter += 1
    #   
    #   debug_line_counter += 2

    instruction_y = 2 * k.MARGIN + k.PUZZLE_Y + self.p.height + 3 * k.TEXT_FONT_SIZE
    font = pg.font.Font(pg.font.match_font(k.FONT, bold = True), k.TEXT_FONT_SIZE)
    for instruction_line_counter in range(k.INSTRUCTIONS) :   
      text = font.render(self.p.instruction[instruction_line_counter], True, k.TEXT_COLOUR)
      self.w.blit(text,(k.MARGIN, instruction_y + instruction_line_counter * k.TEXT_FONT_SIZE))
    text = font.render('Mark: ', True, k.TEXT_COLOUR)
    self.w.blit(text,(k.MARGIN, instruction_y + (k.INSTRUCTIONS + 2) * k.TEXT_FONT_SIZE))
    text = font.render(k.MARKSTYLE[self.p.mark_style_index], True, self.p.palette[self.p.mark_colour_index])
    self.w.blit(text,(k.MARGIN, instruction_y + (k.INSTRUCTIONS + 3) * k.TEXT_FONT_SIZE))

  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render('Solution: ' + (self.cells[self.live_index].solution if self.cells[self.live_index].solution is not None else ''), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     debug_line_counter += 1
  #     text = font.render('Status: ' + str(self.cells[self.live_index].status), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
  #     text = font.render('Solve Status: ' + str(self.cells[self.live_index].cpu_solve_status), True, k.TCOLOUR)
  #     self.w.blit(text,(debug_x ,k.MARGIN + k.PUZZLE_Y + debug_line_counter * k.TEXT_FONT_SIZE))
  #     debug_line_counter += 1
      
  #

    pg.display.update()
  