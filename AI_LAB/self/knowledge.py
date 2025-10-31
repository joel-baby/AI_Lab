class ColorCombinationSystem:
    def __init__(self):
        self.rules = {
            "black" : {"red" : True, "blue": True, "green": True},
            "violet" : {"red" : True, "blue": True, "green": False},
            "orange" : {"red" : True, "blue": False, "green": True},
            "blue" : {"red" : False, "blue": True, "green": True},
        }

        self.colors = ["red","blue","green"]

    def ask_combination(self):
            
        combination = {}

        for color in self.colors:
            ans = input(f"Did you use color {color} yes/no : ").strip().lower()
            combination[color] = ans == "yes"

        self.check_combination(combination)

    def check_combination(self,combination):

        for color, rules in self.rules.items():
            
                print


    
if __name__ == "__main__":

    system = ColorCombinationSystem()

    system.ask_combination()
