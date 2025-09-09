class ClosedRange:
    def __init__(self):
        self.lower_bound = 3
        self.upper_bound = 7

    def __str__(self):
        return f"[{self.lower_bound},{self.upper_bound}]"
    
    def is_included(self, n):
        if (n >= 3 and n <= 7):
            return "Included"
        return "Not included"

class ClosedRangeRefactor:
    def __init__(self, x, y):
        self.lower_bound = x
        self.upper_bound = y

    def __str__(self):
        return f"[{self.lower_bound},{self.upper_bound}]"