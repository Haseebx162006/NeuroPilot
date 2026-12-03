from fuzzy.FuzzyBrakeEngine import fuzzyBreakEngine


class FuzzyEngine:
    @staticmethod
    def breakEngine(speed: float, curvatureAhead: float) -> float : 
        return fuzzyBreakEngine(speed, curvatureAhead)