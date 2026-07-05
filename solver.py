import time
from cell import CellStatus

class Solver() :
  def __init__(self, puzzle) :
    self.puzzle = puzzle
    
    self.verbose = False
    self.reportage = True
    self.solve_start_time = time.time()
    self.solve_end_time = None
    self.solve_time = None
    
    self.score = 0
    self.max_score = 0
    self.solution = []
    self.log = []
    self.solved = False

  def crank(self, verbose = False) :
    self.verbose = verbose
    if verbose :
      self.log.append('CPU Solve')
      self.log.append(time.strftime("%Y-%m-%d %H:%M:%S",time.gmtime(self.solve_start_time)))
    
    if verbose :
        self.log.append('Flush cells of guesses, alloweds and forbiddens')
    self.puzzle.flush()

    # if verbose and self.reportage :
    #   self.progress_report()

    if verbose :
      self.log.append('Score: ' + str(self.puzzle.tally_score()) + ' of max: ' + str(self.puzzle.tally_max_score())) 

    if verbose :
        self.log.append('Utilize givens')
    for cell in self.puzzle.cells :
      cell.given()

    # if verbose and self.reportage :
    #   self.progress_report()

    # if verbose :
    #   self.log.append('Score: ' + str(self.puzzle.tally_score()) + ' of max: ' + str(self.puzzle.tally_max_score())) 

    

    # main solve loop
    cranking = True
    self.score = self.puzzle.tally_score()
    while cranking :
      if verbose :
        self.log.append('Score: ' + str(self.score) + ' of max: ' + str(self.puzzle.tally_max_score()))


      for cell in self.puzzle.cells :

        # Solo - Am I alone?
        # print(f'Am I alone {cell.index}')
        if cell.status == CellStatus.VIRGIN and len(cell.allowed) == 1 :
          cell.set(cell.allowed[0])
          self.solution.append([cell.index, cell.entry])
          if verbose :
            self.log.append(f'Cell {cell.index}: Naked solo. Solve value: {cell.entry}')


        # Pruning
        # Prune unique - Purge known value from unique-neighbourhood allowed lists
        # print(f'Prune out {cell.index}')
        if cell.status == CellStatus.ENTERED : 
          self.prune_unique(cell, verbose)

        # Prune ramp - Prune forbiddens from partner cell based upon ramp constraint
        for nomino in self.puzzle.nominoes :
          if nomino.flavour == 'ramp' and cell.index in nomino.members :
            print(f'Here {cell} {nomino} {verbose}')
            self.prune_ramp(cell, nomino, verbose)
          

        # Hidden Solo - Am I in an alphabet spanning unique-neighbourhood and one of my alloweds appears in none of my neighbours alloweds
        if cell.status == CellStatus.VIRGIN :
          success = False
          if 'Unique Row Constraint' in self.puzzle.constraints :
            success = self.hidden_solo(cell, cell.row_neighbours[:], verbose)
          if not success and 'Unique Column Constraint' in self.puzzle.constraints :
            success = self.hidden_solo(cell, cell.col_neighbours[:], verbose) 
          if not success and 'Unique Box Constraint' in self.puzzle.constraints :
            success = self.hidden_solo(cell, cell.box_neighbours[:], verbose) 
          # need to do abstract neighbourhoods
          # for each neighbourhood in neighbourhoods
          if success :
            continue
        
        # Naked Duet - Am I in am alphabet spanning unique-neighbourhood and I have a pair of alloweds and this pair is identical to one of my neighbours alloweds
        if cell.status == CellStatus.VIRGIN and len(cell.allowed) == 2 :
          success = False
          if 'Unique Row Constraint' in self.puzzle.constraints :
            success = self.naked_duet(cell, cell.row_neighbours[:], verbose)
          if 'Unique Column Constraint' in self.puzzle.constraints :
            success = success or self.naked_duet(cell, cell.col_neighbours[:], verbose) 
          if 'Unique Box Constraint' in self.puzzle.constraints :
            success = success or self.naked_duet(cell, cell.box_neighbours[:], verbose) 
          # need to do abstract neighbourhoods
          if success :
            continue

        # Naked Triplet - Am I in am alphabet spanning unique-neighbourhood and I have a triplet of alloweds and this triplet is identical to two of my neighbours alloweds
        if cell.status == CellStatus.VIRGIN and len(cell.allowed) == 3 :
          success = False
          if 'Unique Row Constraint' in self.puzzle.constraints :
            success = self.naked_triplet(cell, cell.row_neighbours[:], verbose)
          if 'Unique Column Constraint' in self.puzzle.constraints :
            success = success or self.naked_triplet(cell, cell.col_neighbours[:], verbose) 
          if 'Unique Box Constraint' in self.puzzle.constraints :
            success = success or self.naked_triplet(cell, cell.box_neighbours[:], verbose) 
          # need to do abstract neighbourhoods
          if success :
            continue      


        # Hidden Duet - Am I in am alphabet spanning unique-neighbourhood and 2 of my alloweds exclusively appear in one of my neighbours alloweds
        if cell.status == CellStatus.VIRGIN :
          success = False

          if success :
            continue

        # Transitive Duet

        # Triplet

        # X-Wing

         


      new_score = self.puzzle.tally_score()
      # print(f'Scoring {new_score} {self.score}')
      cranking = (new_score > self.score)
      self.score = new_score
      
    if verbose and self.reportage :
      self.progress_report()

    # The unspoken solve tehnique - brute force


    if verbose :
      self.log.append('Solution: ' + str(self.solution))
      self.log.append('Score: ' + str(self.puzzle.tally_score()) + ' of max: ' + str(self.puzzle.tally_max_score()))  

    self.solve_end_time = time.time()  
    self.solve_time = self.solve_end_time - self.solve_start_time
    self.puzzle.solution = self.solution[:]
    
    self.solved = (self.puzzle.tally_score() == self.puzzle.tally_max_score())

    if verbose :
      self.log.append(time.strftime("%Y-%m-%d %H:%M:%S",time.gmtime(self.solve_end_time)))
      self.log.append('Solve time: ' + f'{self.solve_time:.5f}' + ' seconds') 

    print(verbose)
    if verbose :
      for line_item in self.log :
        print(line_item)

    if self.solved :
      self.puzzle.flush()
    print(f'About to save   {self.puzzle.nominoes}')  
    self.puzzle.save()
    
    return self.solved





  def calculate_score(self) :
    pass


  def progress_report(self) :
    for cell in self.puzzle.cells :
      self.log.append('Index:' + str(cell.index) +' Allowed: ' + ','.join(x for x in cell.allowed) +' Forbidden: ' + ','.join(x for x in cell.forbidden))

  def prune_unique(self, cell, verbose = False) :
    prune_value = cell.entry
    prune_targets = []
    for prune_index in cell.unique_neighbours :
      if self.puzzle.cells[prune_index].status == CellStatus.VIRGIN :
        if self.puzzle.cells[prune_index].banish(prune_value) :
          prune_targets.append(prune_index)
    if verbose and len(prune_targets) > 0 :
      self.log.append(f'Pruned the value {prune_value} from cells: ' + ','.join(str(x) for x in prune_targets))

  def prune_ramp(self, cell, ramp, verbose = False) :
    members = ramp.members[:]
    prune_values = []
    if cell.index == ramp.lower_cell :
      partner = [x for x in members if x != ramp.lower_cell][0]
      mini = cell.allowed[0]
      for prune_value in self.puzzle.cells[partner].allowed[:] :
        if prune_value <= mini :
          self.puzzle.cells[partner].banish(prune_value)    
          prune_values.append(prune_value)  
    else :  
      partner = [x for x in members if x != ramp.upper_cell][0]
      maxi = cell.allowed[-1]
      for prune_value in self.puzzle.cells[partner].allowed[:] :
        if prune_value >= maxi :
          self.puzzle.cells[partner].banish(prune_value)    
          prune_values.append(prune_value) 
    if verbose and len(prune_values) > 0 :
      self.log.append(f'Ramp allows to prune from cell f{partner} these values: ' + ','.join(str(x) for x in prune_values))


  def hidden_solo(self, cell, neighbourhood, verbose = False) :
    # print(f'Solo Cell:{cell.index} Neighbourhood:{neighbourhood}')
    if len(neighbourhood) == len(self.puzzle.alphabet) - 1 :
      for guess in cell.allowed :
        # print(f'Allowed:{cell.allowed} Guess:{guess}')
        found = False
        for neighbour in neighbourhood :
          # print(f'Cell:{cell.index} Guess:{guess} Neighbour:{neighbour} Allowed:{self.puzzle.cells[neighbour].allowed}')
          if guess in self.puzzle.cells[neighbour].allowed :
            found = True
            break
        if not found :
          cell.set(guess)
          self.solution.append([cell.index, cell.entry])
          if verbose :
             self.log.append(f'Cell {cell.index}: Unique allowed value {guess} in neighbourhood {neighbourhood}')  
          self.prune_unique(cell, verbose)
          return True
    return False

  def naked_duet(self, cell, neighbourhood, verbose = False) :
    if len(neighbourhood) == len(self.puzzle.alphabet) - 1 :
      partner = None
      for neighbour in neighbourhood :
        if len(self.puzzle.cells[neighbour].allowed) == 2 and cell.allowed == self.puzzle.cells[neighbour].allowed :
          partner = neighbour
          break
      if partner is not None :
        neighbourhood.remove(partner)
        purge_list = [[],[]]
        for neighbour in neighbourhood :
          if self.puzzle.cells[neighbour].banish(cell.allowed[0]) :
            purge_list[0].append(neighbour)
          if self.puzzle.cells[neighbour].banish(cell.allowed[1]) :
            purge_list[1].append(neighbour)
        if verbose :
          if (len(purge_list[0]) > 0 or len(purge_list[1]) > 0) :
            self.log.append(f'Naked Duet ({cell.allowed[0]}, {cell.allowed[1]}) in cells ({cell.index},{partner}): Purge {cell.allowed[0]} from ' + ','.join(str(x) for x in purge_list[0]) + f' and {cell.allowed[1]} from ' + ','.join(str(x) for x in purge_list[1]))
        return (len(purge_list[0]) > 0 or len(purge_list[1]) > 0)
      else :
        return False
    
  def naked_triplet(self, cell, neighbourhood, verbose = False) :
    if len(neighbourhood) == len(self.puzzle.alphabet) - 1 :
      partners = []
      for neighbour in neighbourhood :
        if len(self.puzzle.cells[neighbour].allowed) == 3 and cell.allowed == self.puzzle.cells[neighbour].allowed :
          partners.append(neighbour)
      if len(partners) == 2 :
        neighbourhood.remove(partners[0])
        neighbourhood.remove(partners[1])
        purge_list = [[],[],[]]
        for neighbour in neighbourhood :
          if self.puzzle.cells[neighbour].banish(cell.allowed[0]) :
            purge_list[0].append(neighbour)
          if self.puzzle.cells[neighbour].banish(cell.allowed[1]) :
            purge_list[1].append(neighbour)
          if self.puzzle.cells[neighbour].banish(cell.allowed[2]) :
            purge_list[2].append(neighbour)
        if verbose :
          if (len(purge_list[0]) > 0 or len(purge_list[1]) > 0 or len(purge_list[2]) > 0) :
            log_string = f'Naked Duet ({cell.allowed[0]}, {cell.allowed[1]}, {cell.allowed[2]}) in cells ({cell.index},{partners[0]},{partners[1]}): Purge {cell.allowed[0]} from '
            log_string += ','.join(str(x) for x in purge_list[0]) + f' and {cell.allowed[1]} from '
            log_string += ','.join(str(x) for x in purge_list[1]) + f' and {cell.allowed[2]} from '
            log_string += ','.join(str(x) for x in purge_list[2])
            self.log.append(log_string)
        return (len(purge_list[0]) > 0 or len(purge_list[1]) > 0 or len(purge_list[2]) > 0)
      else :
        return False
         

  def prune_ramp(self, cell, verbose = False) :
    pass

  # def solve_duet(self, cell, verbose = False) :
  #   improving = False
  #   if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #     if len(cell.allowed) == 2 :
  #       duet = cell.allowed[:]
  #       for index in range(cell.index + 1, self.cell_count) :
  #         allows = self.cells[index].allowed[:]
  #         if len(allows) == 2 and duet == allows and self.cohabit([cell.index, index]) :
  #           for ban in duet :
  #             banish_list = []
  #             for nbd in self.neighbourhoods :
  #               if cell.index in nbd and index in nbd:
  #                 for site in nbd :
  #                   if site != cell.index and site != index : 
  #                     if self.cells[site].banish(ban) :
  #                       banish_list.append(site)
  #                       improving = improving or True
  #             banish_list.sort()          
  #             if verbose and len(banish_list) > 0 :
  #               log_text = 'Cells: ' + ', '.join(str(x) for x in banish_list) 
  #               log_text += ' - (' + duet[0] + ', ' + duet [1] + ')-Duet: [' 
  #               log_text += str(cell.index) + ', ' + str(index) + ']'
  #               log_text += ' - Banish: ' + ban
  #               log_text += self.report()
  #               self.log.append(log_text)    
  #   return improving 





    
  
    


# # solving

 

  #   for row in self.rows :
  #     self.neighbourhoods.append(row)
  #   for col in self.cols :
  #     self.neighbourhoods.append(col)
  #   if self.box_constraint :
  #     for box in self.boxes :
  #       self.neighbourhoods.append(box)
  #   if self.main_diagonal :
  #     self.neighbourhoods.append(self.diagonal[0])  
  #     self.neighbourhoods.append(self.diagonal[1])

  #   if self.nomino :
  #     for nomino in self.nominos :
  #       self.neighbourhoods.append(nomino)

  #   if self.renban :
  #     for renban in self.renbans :
  #       self.neighbourhoods.append(renban)
  #   if self.thermo :
  #     for thermo in self.thermos :
  #       self.neighbourhoods.append(thermo)

  #   self.embed_givens(verbose)
  #   for cell in self.cells :
  #     if cell.status == CellStatus.SET:
  #       self.givens.append(cell.index) # only need to do this once during the cpu-solve attempt
  #       self.prune_unique(cell, verbose)
  #   self.given_count = len(self.givens)  

  #   self.deduce(verbose)

  #   self.solve_count = len(self.solves)
  #   self.update_score()
  #   self.score_cpu_solve = self.score_solve  
    
  #   '''
  #   self.determined = (self.starters[:] + self.solves[:])
  #   self.determined.sort()
  #   self.determined_count = len(self.determined)
  #   '''

  #   if verbose :
  #     self.log.append(' ')
  #     self.log.append('* Summary *')
  #     self.log.append('Given: ' + str(self.given_count) + ': ' + ','.join(str(x) for x in self.givens))
  #     self.log.append('Solved: ' + str(self.solve_count) + ': ' + ','.join(str(x) for x in self.solves))
  #     self.log.append(self.report())
  #     self.log.append('Outcome: ' )
  #     for cell in self.cells :
  #       # if len(cell.allowed) > 1 :
  #       self.log.append('Cell: ' + str(cell.index) + ' Allowed: ' + ', '.join(str(x) for x in cell.allowed))


  #     '''
      
     
     
  #     if self.determined_count < (self.cols * self.rows - self.void_count) :
  #       self.log.append('Failed to Solve')
        
  #       self.log.append('Failed to Solve')
  #     else :
  #       self.log.append('Solve success')
  #     self.log.append('Duration: ' + f'{(time.time() - start_time):.2f}')
  #     '''  
  #     for report in self.log :
  #       print(report)
  #   # Refresh for player    
  #   for cell in self.cells :
  #     if cell.status == CellStatus.GUESSED :
  #       cell.status = CellStatus.UNKNOWN
  #     if cell.status == CellStatus.UNKNOWN :
  #       cell.guess = None
  #       cell.allowed = self.alphabet[:]
  #       cell.forbidden = []

  
  #       '''
  #       banish_list += self.banish_out(naughty, cell.row_neighbours[:], cpu_solve_mode)
  #       banish_list += self.banish_out(naughty, cell.col_neighbours[:], cpu_solve_mode)
  #       if self.boxes :
  #         banish_list += self.banish_out(naughty, cell.box_neighbours[:], cpu_solve_mode)
  #       if self.main_diagonal :
  #         if cell.on_main_diagonal[0] :
  #           banish_list += self.banish_out(naughty, cell.main_diagonal_neighbours[0][:], cpu_solve_mode)
  #         if cell.on_main_diagonal[1] :
  #           banish_list += self.banish_out(naughty, cell.main_diagonal_neighbours[1][:], cpu_solve_mode)
  #       if self.near_diagonal :
  #         banish_list += self.banish_out(naughty, cell.TFSJ_neighbours, cpu_solve_mode)
  #       if self.king :
  #         banish_list += self.banish_out(naughty, cell.king_neighbours, cpu_solve_mode)
  #       if self.knight :
  #         banish_list += self.banish_out(naughty, cell.knight_neighbours, cpu_solve_mode)
  #       if self.bishop :
  #         banish_list += self.banish_out(naughty, cell.bishop_neighbours, cpu_solve_mode)
  #       if self.sum_cage :
  #         banish_list += self.banish_out(naughty, cell.cage_neighbours[:], cpu_solve_mode)
  #       if self.nomino: 
  #         banish_list += self.banish_out(naughty, cell.nomino_neighbours[:], cpu_solve_mode)
  #       if cell.in_renban:
  #         banish_list += self.banish_out(naughty, cell.renban_neighbours[:], cpu_solve_mode)
  #       if cell.in_thermo:
  #         banish_list += self.banish_out(naughty, cell.thermo_neighbours[:], cpu_solve_mode)
  #       if cell.in_whisper and self.whisper_constraint:
  #         banish_list += self.banish_out(naughty, cell.whisper_neighbours[:], cpu_solve_mode)
  #       if cell.in_zipper:
  #         banish_list += self.banish_out(naughty, cell.zipper_neighbours[:], cpu_solve_mode)
  #       '''   

  # def banish_out(self, naughty, neighbours, solve_mode = False) :
  #   banish_list = []
  #   for index in neighbours : 
  #     if self.cells[index].banish(naughty) :
  #       banish_list.append(index)
  #   return banish_list
  #      #if solve_mode :    
  #      #   self.goal(self.cells[int(index)], solve_mode, verbose)


  # def prune_in(self, cell, verbose = False) :
  #   # Banish the value of all neighbouring cells in a designated cell
  #   if cell.status == CellStatus.UNKNOWN :
  #     banish_list = []
  #     if self.sudoku :
  #       self.banish_in(cell, cell.col_neighbours[:], verbose)
  #       self.banish_in(cell, cell.row_neighbours[:], verbose)
  #       if self.boxes :
  #         self.banish_in(cell, cell.box_neighbours[:], verbose)
  #       if self.sum_cage :
  #         self.banish_in(cell, cell.sum_cage_neighbours[:], verbose)
  #     if self.kakuro :
  #       self.banish_in(cell, cell.kakuro_neighbours[0][:], verbose)
  #       self.banish_in(cell, cell.kakuro_neighbours[1][:], verbose)
  
  # def banish_in(self, cell, neighbours, verbose = False) :
  #   for index in neighbours :
  #     if self.cells[int(index)].guess is not None :
  #       cell.banish(self.cells[int(index)].guess) 

  # def cohabit(self, cluster) :
  #   for nbd in self.neighbourhoods :
  #     if set(cluster).issubset(nbd) :
  #       return True
  #   return False

  # def whisper_partners(self, value) :
  #   partners = 0
  #   for alpha in self.alphabet[:] :
  #     if abs(aux.chartonum(alpha) - aux.chartonum(value)) >= k.WHISPER_DIFFERENCE :
  #       partners += 1
  #   return partners

  # def deduce(self, verbose = False) : 
    
  #   self.update_score()
  #   self.score_cpu_solve = self.score_solve

  #   # universal whisper purge
  #   if len(self.whispers) > 0 :
  #     for alpha in self.alphabet[:] :
  #       banish_list = []
  #       partners = self.whisper_partners(alpha)
  #       if partners == 0 :
  #         for whisper in self.whispers :
  #           for site in whisper :
  #             if self.cells[site].banish(alpha) :
  #               banish_list.append(site)
  #       elif partners == 1:
  #         for whisper in self.whispers :
  #           for site in whisper[1:-1] :
  #             if self.cells[site].banish(alpha) :
  #               banish_list.append(site)
  #       banish_list.sort()        
  #       if verbose and len(banish_list) > 0 :
  #         log_text = 'Cells: ' + ', '.join(str(x) for x in banish_list)
  #         log_text += ' - Whisper Banish: ' +  alpha
  #         log_text += self.report()
  #         self.log.append(log_text)  

  #   improving = True
  #   while improving :
  #     improving = False

  #     if not improving :
  #       for cell in self.cells :
  #         improving =  self.solve_solo(cell, verbose) or improving

  #     if not improving and self.sudoku :
  #       for nbd in self.neighbourhoods :
  #         if len(nbd) == len(self.alphabet) :
  #           for solo in self.alphabet[:] :
  #             improving = self.solve_hidden_solo(nbd, solo, verbose) or improving
      
  #     if not improving and self.sudoku :
  #       for cell in self.cells :
  #         improving =  self.solve_duet(cell, verbose) or improving

  #     if not improving and self.sudoku :
  #       for nbd in self.neighbourhoods :
  #         if len(nbd) == len(self.alphabet) :
  #           for duet in itertools.combinations(self.alphabet[:], 2) :
  #             improving = self.solve_hidden_duet(nbd, list(duet), verbose) or improving

  #     if not improving and self.sudoku  :
  #       for cell in self.cells :
  #         improving =  self.solve_trio(cell, verbose) or improving

  #     if not improving :
  #       for cell in self.cells :
  #         improving =  self.transitive_duet(cell, verbose) or improving    

  #     if not improving and len(self.sum_cages) > 0 :
  #       if verbose :
  #         pass
  #         # self.log.append('Sudoku Sum Cage ( Complexity: ' + self.sum_cage_complexity + ')' + self.report())
  #       for sum_cage in self.sum_cages :
  #         improving = self.solve_sum_cage(sum_cage[1], sum_cage[0], verbose) or improving    

  #     if not improving and len(self.gates) > 0 :
  #       for gate in self.gates :
  #         if gate[1] == '+' :
  #           improving = self.solve_pair_difference(gate[0], aux.chartonum(gate[2]), verbose) or improving 
  #         elif gate[1] == '*' :
  #           improving = self.solve_pair_ratio(gate[0], aux.chartonum(gate[2]), verbose) or improving
  #         elif gate[1] == 'Σ' :
  #           improving = self.solve_pair_total(gate[0], aux.chartonum(gate[2]), verbose) or improving 

  #     if not improving and len(self.renbans) > 0 :
  #       for renban in self.renbans :
  #         improving = self.solve_renban(renban, verbose) or improving  

  #     if not improving and len(self.thermos) > 0 :
  #       for thermo in self.thermos :
  #         improving = self.solve_thermo(thermo, verbose) or improving
               
  #     if not improving and len(self.arrows) > 0 :
  #       for arrow in self.arrows :
  #         improving = self.solve_arrow(arrow, verbose) or improving

  #     if not improving and len(self.whispers) > 0 :
  #       for whisper in self.whispers :
  #         improving = self.solve_whisper(whisper, verbose) or improving
  #         pass

  #     if not improving and len(self.zippers) > 0 :
  #       for zipper in self.zippers :
  #         improving = self.solve_zipper(zipper, verbose) or improving
  #         pass

  #     '''
  #     # Prune allowed exploiting sum cages
  #     if self.sum_cage :
  #       if verbose :
  #         self.log.append('Strategy: Killer Sudoku - Prune based on cage exclusion')
  #       for cell in self.cells :
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED and cell.in_sum_cage:
  #           self.cage_exclusion(cell, solve_mode, verbose)
  #     if self.kakuro :
  #       if verbose :
  #         self.log.append('Strategy: Kakuro - Prune based on exclusion')
  #       for cell in self.cells :
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED:
  #           print('Kakuro working on cell ....', cell.index)
  #           self.kakuro_exclusion(cell, solve_mode, verbose)  
  #     # Prune allowed exploiting thermos
  #     if self.thermo :
  #       if verbose :
  #         self.log.append('Strategy: Thermo - Prune based on thermo exclusion') 
  #       for cell in self.cells : 
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED and cell.in_thermo:
  #           for allow in cell.allowed[:] :
  #             if (cell.thermo_up is not None) and int(allow) >= max([int(x) for x in self.cells[cell.thermo_up].allowed[:]]) :
  #               cell.banish(allow)
  #               self.log.append('Cell: ' + str(cell.index) + ' (' + ', '.join(str(x) for x in cell.allowed) + ')' +  ', Thermo forbids ' + allow)
  #             if (cell.thermo_down is not None) and int(allow) <= min([int(x) for x in self.cells[cell.thermo_down].allowed[:]]) :
  #               cell.banish(allow)
  #               self.log.append('Cell: ' + str(cell.index) + ' (' + ', '.join(str(x) for x in cell.allowed) + ')' +  ', Thermo forbids ' + allow)
      
  #     # Search for instances where there are identical allowed-pairs in a col, row or box
  #     if self.sudoku :
  #       if verbose :
  #         self.log.append('Strategy: Sudoku - Prune based on identical allowed-pairs in neighbourhood ...')              
  #       for cell in self.cells :
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #           if len(cell.allowed) == 2 :
  #             self.duet(cell, cell.allowed[:], cell.col_neighbours[:], 'col', solve_mode, verbose)
  #             self.duet(cell, cell.allowed[:], cell.row_neighbours[:], 'row', solve_mode, verbose)
  #             if self.boxes :
  #               self.duet(cell, cell.allowed[:], cell.box_neighbours[:], 'box', solve_mode, verbose)
  #     # Search for instances there are transitive chains of allowed-pairs exist in a col, row or box 
  #     if self.sudoku :       
  #       if verbose :
  #         self.log.append('Strategy: Sudoku - Prune based on transitive allowed-pairs in neighbourhood ...')
  #       for cell in self.cells :
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #           if len(cell.allowed) == 2 :
  #             self.transitive_duet(cell, cell.allowed[:], cell.col_neighbours[:], 'col', solve_mode, verbose)
  #             self.transitive_duet(cell, cell.allowed[:], cell.row_neighbours[:], 'row', solve_mode, verbose)
  #             if self.boxes :
  #               self.transitive_duet(cell, cell.allowed[:], cell.box_neighbours[:], 'box', solve_mode, verbose)
  #     # Search for sudoku sniping opportunities          
  #     if self.sudoku and self.boxes :      
  #       if verbose :
  #         self.log.append('Strategy: Sudoku - Prune based on sniping')
  #       for cell in self.cells :  
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #           self.sniper(cell, solve_mode, verbose)
  #     # Search for instances where there are identical allowed-pairs in a col, row or box
  #     if self.sudoku :
  #       if verbose :
  #         self.log.append('Strategy: Sudoku - Prune based on identical allowed-triplets in neighbourhood ...')
  #       for cell in self.cells :
  #         if cell.cpu_solve_status == CellStatus.UNSOLVED : 
  #           if len(cell.allowed) == 3 :         
  #             self.triplet(cell, cell.allowed[:], cell.col_neighbours[:], 'col', solve_mode, verbose)
  #             self.triplet(cell, cell.allowed[:], cell.row_neighbours[:], 'row', solve_mode, verbose)
  #             if self.boxes :
  #               self.triplet(cell, cell.allowed[:], cell.box_neighbours[:], 'box', solve_mode, verbose)
  #     # Final prune out
  #     if self.sudoku :
  #       if verbose :
  #         self.log.append('Strategy: Sudoku - Prune based on new answers') 
  #       for cell in self.cells :
  #         self.prune_unique(cell, solve_mode, verbose)
          
  #     if verbose :
  #       self.log.append(self.report_score())
  #     self.update_score()
  #     self.solution_count = len(self.solves)
  #     if cpu_solve_mode :
  #       self.score_cpu_solve = self.score_solve  
  #     improving = self.score_cpu_solve > current_score
  #     if self.score_cpu_solve >= self.score_max :
  #       self.solution = True
  #       break
  #     '''

  # # Checks to see if we have reached our goal of unique allowed 
  # def solve_solo(self, cell, verbose = False) :
  #   if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #     if len(cell.allowed) == 1 :
  #       cell.solution = cell.allowed[0]
  #       cell.guess = cell.solution
  #       self.solves.append(cell.index)
  #       cell.cpu_solve_status = CellStatus.SOLVED
  #       cell.status = CellStatus.GUESSED 
  #       if verbose :
  #         log_text = 'Cell: ' + str(cell.index) + ' - Solo: ' + cell.allowed[0]
  #         log_text += self.report()
  #         self.log.append(log_text)
  #       self.prune_unique(cell, verbose)
  #       return True
  #   return False
  


  # def solve_hidden_duet(self, nbd, duet, verbose = False) :
  #   improving = False
  #   presence_count = 0
  #   target = []
  #   for site in nbd :
  #     if self.cells[site].solution == duet[0] or self.cells[site].solution == duet[1] : 
  #       return False
  #     if duet[0] in self.cells[site].allowed[:] and duet[1] not in self.cells[site].allowed[:] :
  #       return False
  #     if duet[1] in self.cells[site].allowed[:] and duet[0] not in self.cells[site].allowed[:] :
  #       return False  
  #     if set(duet).issubset(self.cells[site].allowed[:]) :
  #       presence_count += 1
  #       target.append(site)
  #     if presence_count > 2 :
  #       return False
  #   if presence_count == 2 :
  #     for site in target :
  #       banish_list= []
  #       for allow in self.alphabet[:] :
  #         if allow not in duet :
  #           if self.cells[site].banish(allow) :
  #             banish_list.append(allow)
  #             improving = improving or True
  #       banish_list.sort()          
  #       if verbose and len(banish_list) > 0:
  #         log_text = 'Cell: ' + str(site) + ' - Hidden (' + duet[0] + ', ' + duet[1] + ')-Duet: ' 
  #         log_text += '[' + str(target[0]) + ', ' + str(target[1]) + '] '
  #         log_text += '- Banish ' +  ', '.join(x for x in banish_list) 
  #         log_text += self.report()
  #         self.log.append(log_text)
  #   return improving    

  # def solve_trio(self, cell, verbose = False) :
  #   improving = False
  #   if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #     if len(cell.allowed) == 3 :
  #       trio = cell.allowed[:]
  #       for index_1 in range(cell.index + 1, self.cell_count) :
  #         allows = self.cells[index_1].allowed[:]
  #         if len(allows) == 3 and trio == allows :
  #           for index_2 in range(index_1 + 1, self.cell_count) :
  #             allows = self.cells[index_2].allowed[:]
  #             if len(allows) == 3 and trio == allows and self.cohabit([cell.index, index_1, index_2]) :
  #               for ban in trio :
  #                 banish_list = []
  #                 for nbd in self.neighbourhoods :
  #                   if cell.index in nbd and index_1 in nbd and index_2 in nbd: 
  #                     for site in nbd :
  #                       if site != cell.index and site != index_1 and site != index_2 : 
  #                         if self.cells[site].banish(ban) :
  #                           banish_list.append(site)
  #                           improving = improving or True
  #                   banish_list.sort()          
  #                   if verbose and len(banish_list) > 0 :
  #                     log_text = 'Cells: ' + ', '.join(str(x) for x in banish_list) 
  #                     log_text += ' - (' + trio[0] + ', ' + trio[1] + ', ' + trio[2] + ')-Trio: [' 
  #                     log_text += str(cell.index) + ', ' + str(index_1) + ', ' + str(index_2) + ']'
  #                     log_text += ' - Banish: ' + ban
  #                     log_text += self.report()
  #                     self.log.append(log_text)    
  #   return improving 


  # def transitive_duet(self, cell, verbose = False) :
  #   return False


  # def old_triplet(self, cell, triple, neighbours, hood, solve_mode = False, verbose = False) :
  #   matching = 0
  #   triplet = [str(cell.index)]
  #   for neighbour in neighbours :
  #     if cell.index < int(neighbour) :
  #       if len(self.cells[int(neighbour)].allowed) == 3 :
  #         if (cell.allowed == self.cells[int(neighbour)].allowed) :
  #           matching += 1
  #           triplet.append(neighbour)
  #   if matching >= 2 :
  #     for neighbour in neighbours :
  #       if self.cells[int(neighbour)].cpu_solve_status == CellStatus.UNSOLVED :
  #         if neighbour not in triplet :
  #           for triplet_value in cell.allowed[:] :
  #             pre_banish = self.cells[int(neighbour)].allowed[:]
  #             if self.cells[int(neighbour)].banish(triplet_value) :
  #               if verbose :
  #                 post_banish = pre_banish[:]
  #                 post_banish.remove(triplet_value)
  #                 self.log.append('Cell: ' + str(cell.index) + ', ' + hood + '-triplet with: ' + ', '.join(triplet) + ' - ' + ', '.join(cell.allowed))
  #                 self.log.append('Cell: ' + neighbour + ' (' + ', '.join(pre_banish) + ') -> Remove ' + triplet_value + ' -> (' + ', '.join(post_banish) + ')')
  #             if solve_mode :
  #               self.goal(self.cells[int(neighbour)], solve_mode, verbose) 

  # def old_transitive_duet(self, cell, pair, neighbours, hood, solve_mode = False, verbose = False) :
  #   second = None
  #   third = None
  #   for neighbour in neighbours :
  #     if cell.index < int(neighbour) :
  #       if len(self.cells[int(neighbour)].allowed) == 2 :
  #         if pair[0] in self.cells[int(neighbour)].allowed and pair[1] not in self.cells[int(neighbour)].allowed :
  #           second = neighbour
  #           grail = self.cells[int(neighbour)].allowed[:]
  #           grail.remove(pair[0])
  #           grail.append(pair[1])
  #           grail.sort()
  #           #self.godlog.append('Grail is ' + ', '.join(grail))
  #           break
  #   if second is not None :
  #     for neighbour in neighbours :
  #       if len(self.cells[int(neighbour)].allowed) == 2 :
  #         if self.cells[int(neighbour)].allowed == grail :
  #           #self.godlog.append('Match ' + ', '.join(self.cells[int(neighbour)].allowed))
  #           third = neighbour
  #           break
  #   if third is not None :
  #     grail.append(pair[0])
  #     # CellStatus.GUESSED
  #     for neighbour in neighbours :
  #       if neighbour != second and neighbour != third :
  #         for banish_value in grail :
  #           pre_banish = self.cells[int(neighbour)].allowed[:]
  #           if self.cells[int(neighbour)].banish(banish_value) :
  #             if verbose :
  #                 post_banish = pre_banish[:]
  #                 post_banish.remove(banish_value)
  #                 self.log.append('Cell: ' + str(cell.index) + ', ' + hood + '-duet chain with: ' + second + ' and  '+ third)
  #                 self.log.append(', '.join(self.cells[cell.index].allowed) + ' - ' + ', '.join(self.cells[int(second)].allowed) + ' - ' + ', '.join(self.cells[int(third)].allowed))
  #                 self.log.append('Cell: ' + neighbour + ', Allowed: ' + ', '.join(pre_banish) + ' -> remove ' + banish_value + ' -> Allowed: ' + ', '.join(post_banish))
  #           if solve_mode :
  #             self.goal(self.cells[int(neighbour)], solve_mode, verbose)

  # def sniper(self, cell, solve_mode = False, verbose = False) :
  #   col_check = True
  #   row_check = True
  #   for target in cell.allowed[:] :
  #     locations = []
  #     for neighbour in cell.box_neighbours[:] :
  #       if target in self.cells[int(neighbour)].allowed :
  #         locations.append(neighbour)
  #     for location in locations :
  #       if location not in cell.col_neighbours[:] :
  #         col_check = False  
  #       if location not in cell.row_neighbours[:] :
  #         row_check = False
  #     if col_check :
  #       if verbose :
  #          for neighbour in cell.col_neighbours[:] :
  #            if neighbour not in locations :
  #             pre_banish = self.cells[int(neighbour)].allowed[:]
  #             if self.cells[int(neighbour)].banish(target) :
  #               if verbose :
  #                 post_banish = pre_banish[:]
  #                 post_banish.remove(target)
  #                 self.log.append('Cell: ' + str(cell.index) + ' Target: ' + target + ', Column snipe')
  #                 self.log.append('Cell: ' + neighbour + ', (' + ', '.join(pre_banish) + ' -> Remove ' + target + ' -> (' + ', '.join(post_banish) + ')')
  #             self.goal(self.cells[int(neighbour)], solve_mode, verbose)
  #     elif row_check :
  #       if verbose :
  #          for neighbour in cell.row_neighbours[:] :
  #            if neighbour not in locations :
  #             pre_banish = self.cells[int(neighbour)].allowed[:]
  #             if self.cells[int(neighbour)].banish(target) :
  #               if verbose :
  #                 post_banish = pre_banish[:]
  #                 post_banish.remove(target)
  #                 self.log.append('Cell: ' + str(cell.index) + ' Target: ' + target + ', Row snipe')
  #                 self.log.append('Cell: ' + neighbour + ', (' + ', '.join(pre_banish) + ' -> Remove ' + target + ' -> (' + ', '.join(post_banish) + ')')
  #             self.goal(self.cells[int(neighbour)], solve_mode, verbose)
  #     col_check = True
  #     row_check = True

  # # sum cage sudoku tools
  # def cage_exclusion(self, cell, solve_mode = False, verbose = False) :
  #   all_keys = self.keys(len(cell.cage_neighbours) + 1, cell.cage_total)
  #   for allow in cell.allowed[:] :
  #     failing = True
  #     for key in all_keys :
  #       matching = False
  #       if int(allow) == key[0] :
  #         matching = True
  #         for index in range(len(cell.cage_neighbours)) :
  #           matching = matching and (str(key[index+1]) in self.cells[cell.cage_neighbours[index]].allowed[:])
  #       if matching :
  #         failing = False
  #     if failing :
  #       if verbose:
  #         log_text = 'Cell: ' + str(cell.index) + ' (' + ', '.join(str(x) for x in cell.allowed) + ')' + ', Cage allows banishment of ' + allow
  #         log_text += self.report(log_text)
  #         self.log.append()
  #       cell.banish(allow)    

  # def solve_sum_cage(self, sites, total, verbose = False) :
  #   return False
  #   #
  #   #
  #   #
  #   if total == '?' :
  #     return self.solve_sum_cage_unknown(sites, verbose)
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in sites] :
  #     improving = False
  #     minimum = min([aux.chartonum(x) for x in self.alphabet[:]])
  #     maximum = max([aux.chartonum(x) for x in self.alphabet[:]])
  #     solve_sites = [x for x in sites if self.cells[x].status == CellStatus.UNKNOWN]
  #     if solve_sites <= self.sum_cage_complexity :
  #       partial_sum = sum([aux.chartonum(self.cells[x].guess) for x in sites if self.cells[x].status == CellStatus.GUESSED])
  #       keys = list(aux.keys_gen(len(solve_sites), total - partial_sum, minimum, maximum))
  #       if self.cohabit(solve_sites) :
  #         keys = [x for x in keys if len(set(x)) == len(x)]
  #     return improving
  #   else :
  #     return False

  # def solve_sum_cage_unknown(self, sites, verbose = False) :
  #   return False

  # def solve_renban(self, renban, verbose = False) :
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in renban] :
  #     improving = False
  #     min_max_allow = min([aux.chartonum(self.cells[x].allowed[-1]) for x in renban])
  #     upper_threshold = min_max_allow + len(renban)
  #     max_min_allow = max([aux.chartonum(self.cells[x].allowed[0]) for x in renban])
  #     lower_threshold = max_min_allow - len(renban)
  #     for site in renban :
  #       banish_list = []
  #       for allow in self.cells[site].allowed[:] : 
  #         if aux.chartonum(allow) >= upper_threshold or aux.chartonum(allow) <= lower_threshold :
  #           self.cells[site].banish(allow)
  #           banish_list.append(allow)
  #           improving = improving or True
  #       banish_list.sort()    
  #       if verbose and len(banish_list) > 0 :
  #         log_text = 'Cell: ' + str(site) + ' - Renban Banish: ' + ', '.join(x for x in banish_list)
  #         log_text += self.report()
  #         self.log.append(log_text)
  #     return improving
  #   else :
  #     return False  

  # def solve_thermo(self, thermo, verbose = False) :
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in thermo] :
  #     improving = False
  #     # up banish
  #     for site in range(1,len(thermo)) :
  #       if self.cells[thermo[site]].status == CellStatus.UNKNOWN :
  #         banish_list = []
  #         threshold = min([aux.chartonum(x) for x in self.cells[thermo[site-1]].allowed[:]])
  #         for allow in [aux.chartonum(x) for x in self.cells[thermo[site]].allowed[:]] :
  #           if allow <= threshold :
  #             self.cells[thermo[site]].banish(aux.numtochar(allow))
  #             banish_list.append(aux.numtochar(allow))
  #             improving = improving or True
  #         if verbose and len(banish_list) > 0 :
  #           log_text = 'Cell: ' + str(thermo[site]) + ' - Thermo Banish: ' + ', '.join(x for x in banish_list)
  #           log_text += self.report()
  #           self.log.append(log_text)
  #     # down banish
  #     for site in range(len(thermo)-2,-1,-1) :
  #       if self.cells[thermo[site]].status == CellStatus.UNKNOWN :
  #         banish_list = []
  #         threshold = max([aux.chartonum(x) for x in self.cells[thermo[site+1]].allowed[:]])
  #         for allow in [aux.chartonum(x) for x in self.cells[thermo[site]].allowed[:]] :
  #           if allow >= threshold :
  #             self.cells[thermo[site]].banish(aux.numtochar(allow))
  #             banish_list.append(aux.numtochar(allow))
  #             improving = improving or True
  #         if verbose and len(banish_list) > 0 :
  #           log_text = 'Cell: ' + str(thermo[site]) + ' - Thermo Banish: ' + ', '.join(x for x in banish_list)
  #           log_text += self.report()
  #           self.log.append(log_text)
  #     return improving     
  #   else :
  #     return False

  # def solve_arrow(self, arrow, verbose = False)  :
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in arrow] :
  #     improving = False
      
  #     return improving
  #   else :  
  #     return False

  # def solve_whisper(self, whisper, verbose = False) :
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in whisper] :
  #     improving = False
  #     # pairwise solve on whisper
  #     for site in range(len(whisper)-1) :
  #       improving = self.solve_pair_difference([whisper[site], whisper[site+1]], k.WHISPER_DIFFERENCE, verbose) or improving
  #     return improving
  #   else :
  #     return False

  # def solve_zipper(self, zipper, verbose = False) :
  #   if CellStatus.UNKNOWN in [self.cells[x].status for x in zipper] :
  #     if len(zipper) % 2 == 0 :
  #       return self.solve_even_zipper(zipper, verbose) 
  #     else :
  #       return self.solve_odd_zipper(zipper, verbose) 
  #   else :
  #     return False

  # def solve_odd_zipper(self, zipper, verbose = False) :
  #   zipper_middle = zipper[math.floor(len(zipper) / 2)]
  #   if self.cells[zipper_middle].status == CellStatus.UNKNOWN :
  #     pass
  #   return False

  # def solve_even_zipper(self, zipper, verbose = False) :
  #   return False

  # def solve_pair_difference(self, pair, difference, verbose):
  #   improving = False
  #   for site in range(2) :
  #     if self.cells[pair[site]].status == CellStatus.UNKNOWN :
  #       banish_list = []
  #       for allow in [aux.chartonum(x) for x in self.cells[pair[site]].allowed[:]] :
  #         if ((allow + difference) not in [aux.chartonum(x) for x in self.cells[pair[(site + 1) % 2]].allowed[:]] and 
  #             (allow - difference) not in [aux.chartonum(x) for x in self.cells[pair[(site + 1) % 2]].allowed[:]]) :
  #           self.cells[pair[site]].banish(aux.numtochar(allow))
  #           banish_list.append(aux.numtochar(allow))
  #           improving = improving or True
  #       if verbose and len(banish_list) > 0 :
  #         log_text = 'Cell: ' + str(pair[site]) + ' - Increment Banish: ' + ', '.join(x for x in banish_list)
  #         log_text += self.report()
  #         self.log.append(log_text)
  #   return improving         
 
  # def solve_pair_ratio(self, pair, ratio, verbose) :
  #   improving = False
  #   for site in range(2) :
  #     if self.cells[pair[site]].status == CellStatus.UNKNOWN :
  #       banish_list = []
  #       for allow in [aux.chartonum(x) for x in self.cells[pair[site]].allowed[:]] :
  #         if ((allow * ratio) not in [aux.chartonum(x) for x in self.cells[pair[(site + 1) % 2]].allowed[:]] and 
  #             ( allow % ratio != 0 or 
  #             math.floor(allow / ratio) not in [aux.chartonum(x) for x in self.cells[pair[(site + 1) % 2]].allowed[:]])) :
  #           self.cells[pair[site]].banish(aux.numtochar(allow))
  #           banish_list.append(aux.numtochar(allow))
  #           improving = improving or True
  #       if verbose and len(banish_list) > 0 :
  #         log_text = 'Cell: ' + str(pair[site]) + ' - Ratio Banish: ' + ', '.join(x for x in banish_list)
  #         log_text += self.report()
  #         self.log.append(log_text)
  #   return improving  

  # def solve_pair_total(self, pair, total,verbose) :
  #   improving = False
  #   for site in range(2) :
  #     if self.cells[pair[site]].status == CellStatus.UNKNOWN :
  #       banish_list = []
  #       for allow in [aux.chartonum(x) for x in self.cells[pair[site]].allowed[:]] :
  #         if (total - allow) not in [aux.chartonum(x) for x in self.cells[pair[(site + 1) % 2]].allowed[:]] :
  #           self.cells[pair[site]].banish(aux.numtochar(allow))
  #           banish_list.append(aux.numtochar(allow))
  #           improving = improving or True
  #       if verbose and len(banish_list) > 0 :
  #         log_text = 'Cell: ' + str(pair[site]) + ' - Sum Banish: ' + ', '.join(x for x in banish_list)
  #         log_text += self.report()
  #         self.log.append(log_text)
  #   return improving

  


  # def kakuro_exclusion(self, cell, solve_mode = False, verbose = False) :
  #   for i in range(2) :
  #     if len(cell.kakuro_neighbours[i]) > 0 :
  #       all_keys = self.keys(len(cell.kakuro_neighbours[i]) + 1, cell.kakuro_values[i])
  #       for allow in cell.allowed[:] :
  #         failing = True
  #         for key in all_keys :
  #           matching = False
  #           if int(allow) == key[0] :
  #             matching = True
  #             for index in range(len(cell.kakuro_neighbours[i])) :
  #               matching = matching and (str(key[index+1]) in self.cells[cell.kakuro_neighbours[i][index]].allowed[:])
  #           if matching :
  #             failing = False
  #         if failing :
  #           if verbose:
  #             self.log.append('Cell: ' + str(cell.index) + ' (' + ', '.join(str(x) for x in cell.allowed) + ')' + ', Kakuro banishment of ' + allow)
  #           cell.banish(allow)    
  #   if cell.cpu_solve_status == CellStatus.UNSOLVED :
  #     if len(cell.allowed) == 1  :
  #       if verbose :
  #         self.log.append('Cell: ' + str(cell.index) + ' (' + ', '.join(str(x) for x in cell.allowed) + ')' +
  #                         ', Reduced to single allowed value: ' + cell.allowed[0])
  #       cell.status = CellStatus.GUESSED
  #       cell.cpu_solve_status = CellStatus.SOLVED
  #       cell.solution = cell.allowed[0]
  #       cell.guess = cell.solution
  #       self.solve_count += 1
  #       self.solves.append(cell.index)


