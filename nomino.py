from enum import Enum

class NominoStyle(Enum) :
  INVISIBLE = 0
  SQUARES = 1
  CIRCLES = 2
  LINES = 3
  CAGE = 4

class Nomino:

  def __init__(self, members, uniqueness = True) :

    self.dict = {
      'flavour':      'vanilla',
      'members':      members,
      'mem_mut':      False,
      'uniqueness':   uniqueness,
      'style':        NominoStyle.INVISIBLE,
      'colour':       None
    }
    # 
    # self.linkage = False
    # self.linkage_members = []
    
    # self.constraints =  []
        
  def generate_dict(self) :
    return self.dict

class Mine(Nomino) :

   def __init__(self, members, mine_constraint) :
    super().__init__(members, False)
    self.dict['flavour'] = 'mine'
    self.dict['constraint'] = mine_constraint



class Wormhole(Nomino) :
    
  def __init__(self, members) :
    super().__init__(members, False)


class Ramp(Nomino) :

  # Nomino that constrains a pair of cells in a greater than relationship - futoshiki puzzle
    
  def __init__(self, members, lower, upper) :
    super().__init__(members, True)
    self.flavour = 'ramp'
    self.lower_cell = lower
    self.upper_cell = upper
    self.ramp_arc_start = None
    self.ramp_arc_stop = None
    self.ramp_angles()

  def generate_dict(self) :
    self.nominodict = super(Ramp, self).generate_dict()
    self.nominodict['lower_cell'] = self.lower_cell
    self.nominodict['upper_cell'] = self.upper_cell
    return self.nominodict

  def ramp_angles(self) :
    pie = 3.1415
    if self.lower_cell == self.upper_cell - 1 :
      self.ramp_arc_start = 3 / 2 * pie + 0.02
      self.ramp_arc_stop = 1 / 2 * pie - 0.02
    elif self.lower_cell == self.upper_cell + 1 :
      self.ramp_arc_start = 1 / 2 * pie + 0.02
      self.ramp_arc_stop = 3 / 2 * pie - 0.02
    elif self.lower_cell < self.upper_cell :
      self.ramp_arc_start = pie + 0.02
      self.ramp_arc_stop = 2 * pie - 0.02
    elif self.lower_cell > self.upper_cell :
      self.ramp_arc_start = 0.02
      self.ramp_arc_stop = pie - 0.02
    else :
      print('Warning:Ramp angle relationship problem')



class Gap(Nomino) :

  # Nomino that is a ramp but of a specific difference
    
  def __init__(self, members, span = 2) :
    super().__init__(members, True)
    self.span = span
    
class AbGap(Nomino) :

   # Nomino that is a gap but the direction is not determined on the magnitude
    
  def __init__(self, members, span = 2) :
    super().__init__(members, True)
    self.span = span

class Ratio(Nomino) :

  # Nomino that is a abgap with a multiplicative rather than an additive difference
    
  def __init__(self, members, factor = 2) :
    super().__init__(members, True)
    self.factor = factor

class Summer(Nomino) :

  def __init__(self, members, uniqueness = True, total = None) :
    super().__init__(members, uniqueness)
    self.total = total
