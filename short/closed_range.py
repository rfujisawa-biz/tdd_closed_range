class ClosedRange:
    def __init__(self):
        self.lower_bound = 3
        self.upper_bound = 7

    def __str__(self):
        return "[3,7]"

    def to_string(self):
        return f"[{self.lower_bound},{self.upper_bound}]"
    
    def is_included(self, n):
        if (n >= 3 and n <= 7):
            return "Included"
        return "Not included"
