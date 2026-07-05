import argparse

import konstants as k

import architect as arch
import puzzle as puz
import pygame as pg
# import solver as sol
import game as g



if __name__ == "__main__" :

  pg.init()
  
  # handle potential pre-saved puzzle
  argparser = argparse.ArgumentParser(description='Argument parser for potential puzzle filename found in ' + k.PUZZLE_PATH)
  argparser.add_argument('file_name', nargs='?', default = None)
  args = argparser.parse_args()

  # build a puzzle or use file argument
  if args.file_name is None:
    architect = arch.Architect()
    if architect.build() :
      puzzle_file = k.PUZZLE_PATH + architect.puzzle.title
    else :
      print(f'Aborted puzzle creation during universal construction step')
      raise SystemExit
  else : 
    puzzle_file = k.PUZZLE_PATH + args.file_name
    
  puzzle = puz.Puzzle.puzzle_from_file(puzzle_file)
  game = g.Game(puzzle, "solving phase")
  game.run()

  # # cpu attempt to solve the puzzle
  # solver = sol.Solver(puzzle)
  
  # if solver.crank(True) or True :
  #   # puzzle.save()
  #   puzzle = puz.Puzzle.puzzle_from_file(puzzle_file)
  # else :
  #   puzzle.save()
  #   puzzle = puz.Puzzle.puzzle_from_file(puzzle_file)
  #   puzzle.pencil_allows()

  # # add solve path to file?

  # # puzzle_file = k.PUZZLE_PATH + 'The Week 938'

  #while game.running :
  #  game.puzzle_create()
  #  game.puzzle_load()
  #  game.puzzle_cpu_solve()
  #  game.puzzle_play()
  #  game.reset()
  # pg.quit()
