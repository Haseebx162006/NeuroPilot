from fuzzy.FuzzyBrakeEngine import fuzzyBreakEngine


class FuzzyEngine:
    @staticmethod
    def fuzzyCollisionRisk(speed: float, curvatureAhead: float) -> float : 
        return fuzzyBreakEngine(speed, curvatureAhead)

    @staticmethod
    def fuzzyCollisionRisk(opponentGap: float, closingSpeed: float) -> float : 
        return fuzzyBreakEngine(opponentGap, closingSpeed)