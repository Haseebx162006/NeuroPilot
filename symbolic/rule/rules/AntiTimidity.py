from symbolic.rule.Decision import Decision
from symbolic.rule.Rule import Rule


AntiTimidity = Rule(
    id = "R12 AntiTimidity",
    priority = 20,
    condition = lambda fact, _: fact.clearRoad and fact.speedLow,
    action = lambda _: Decision(throttleMin = 0.5)
)