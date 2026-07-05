import konstants as k

import painter as paint
import handler as handy
import judge as judge
import solver as solve

import pygame as pg
import math
import auxiliary as aux
import json
import string
import time
from puzzle import Puzzle
from cell import CellStatus


class Game() :
  def __init__(self, puzzle, description) :
    self.w = pg.display.set_mode([k.WINDOW_WIDTH,k.WINDOW_HEIGHT])
    pg.display.set_caption(k.WINDOW_CAPTION)
    self.p = puzzle
    self.description = description 
    self.handler = handy.Handler(self.w, self.p)
    self.painter = paint.Painter(self.w, self.p)
    self.judge = judge.Judge(self.p)
    self.playing = None
    self.trouble = None


  
  # def puzzle_cpu_solve(self) :
  #   if self.running and not self.resetting :
  #     self.puzzle.cpu_solve(True)

  # def puzzle_play(self) :
  #   if self.running and not self.resetting :
  #     # self.mode = "solving"
  #     #self.puzzle.solve_start_time = time.time
  #     #self.puzzle.embed_givens()  
  #     self.run()    

  def run(self) :
    self.playing = True
    self.trouble = False
    while self.playing :
      self.playing, self.trouble = self.handle()
      if self.p.needs_checkup :
        self.adjudicate()
      self.update()
      self.render()
    if self.trouble :
      print(f'Exited during {self.description}')
      raise SystemExit
    if self.description == 'architect phase' :
      self.p.lockdown()
      self.p.save()
    else :
      self.p.save(True)
    return self.p


  def handle(self) :
    return self.handler.handle()

  def adjudicate(self) :
    return self.judge.adjudicate() 
  
  def update(self) :
    return self.handler.update()
    
  def render(self) :
    return self.painter.render()
    

  # def reset(self) :
  #   self.puzzle_file = ''
  #   self.resetting = False

      

