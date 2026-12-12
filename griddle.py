# this is a REPL

from cmd import Cmd
from puzzle import Puzzle

class Griddle(Cmd) :
    intro = "Griddle - the grid REPL\n? to list commands\n"
    prompt = "grid > "
    p = Puzzle()

    # default behaviour is for an empty line to execute previous command. this ensures empty lines do nothing 
    def emptyline(self):
         pass

    # do_??? gives you the help infrastructure for free
    # help_??? slots in help text
    # arg variable ends up being arg without the command. It is a nevessary parameter even if not used

    # handle ctril+d
    def do_EOF(self, arg) :
        return self.do_quit(arg)
    
    def do_fix(self, arg) :
        args = arg.split()
        if len(args)> 0 :
            if args[0] == "t" :
                if len(args)> 1 :
                    self.p.set_title(args[1])
            elif args[0] == "r" :
                if len(args)> 1 and args[1].isdigit() :
                    self.p.set_row_count(int(args[1]))
                    print(f"Fixing row count to {int(args[1])}")
                    print(f"Alphabet is now {self.p.alphabet}")
                else :
                    print("Row count fix error")  
            elif args[0] == "c" :
                if len(args)> 1 and args[1].isdigit() :
                    self.p.set_col_count(int(args[1]))
                    print(f"Fixing column count to {int(args[1])}")
                    print(f"Alphabet is now {self.p.alphabet}") 
                else :
                    print("Column count fix error") 

    def help_fix(self, arg):
        print("fi(x) the current puzzle")

    def do_load(self, arg):
        pass

    def help_load(self):
        print("(l)oad a puzzle")

    def do_display(self, arg):
        print(str(self.p))

    def help_display(self):
        print("(d)isplay the puzzle")

    def do_quit(self, arg):
        print("Quitting griddle")
        # save puzzle ?
        return True

    def help_quit(self):
        print("(q)uit the griddle")

    def do_save(self, arg):
        pass
   
    def help_save(self):
        print("(s)ave the current puzzle")

    def do_solve(self, arg):
        pass

    def help_solve(self):
        print("(z) solve the current puzzle")
   
    # applies to all entries that do no trigger above
    def default(self, arg) :
        args = arg.split()
        if args[0] == "d" :
            return self.do_display(arg)
        elif args[0] == "q" :
            return self.do_quit(arg)
        elif args[0] == "x" :
            return self.do_fix(" ".join(args[1:]))
        print(f"Unknown command: {arg}")
        arg = ""

if __name__ == "__main__" :
  Griddle().cmdloop()




# import code
# from types import ModuleType
# from typing import Optionl


# class Repl(code.InteractiveConsole):
#     def runsource(self, source, filename="", symbol="single"):
#         if not source.endswith(";"):
#             return True
#         print("Echo:", source)

# repl = Repl()
# repl.interact(  banner = "Griddle - Grid Puzzle REPL",
#                 exitmsg = "Closing Griddle",
#                 prompt = "Grid>" )
