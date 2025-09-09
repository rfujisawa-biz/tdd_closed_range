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
    def __init__(self, lower_bound, upper_bound):
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound

    def __str__(self):
        return f"[{self.lower_bound},{self.upper_bound}]"
    
    def is_included(self, n): 
        if (self.lower_bound <= n <= self.upper_bound):
            return "Included"
        return "Not included"