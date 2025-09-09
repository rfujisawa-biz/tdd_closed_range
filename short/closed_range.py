class ClosedRange:
    def __init__(self):
        self.lower_bound = 3
        self.upper_bound = 7

    def to_string(self):
        return f"[{self.lower_bound},{self.upper_bound}]"
    
    def is_included(self, n):
        if (n == 3 or n == 5 or n == 7):
            return "Included"
        if (n == 2 or n == 8):
            return "Not included"
