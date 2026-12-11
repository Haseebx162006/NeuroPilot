from symbolic.rule.Decision import Decision
from symbolic.rule.Rule import Rule


StallRecovery = Rule(
    id = "R13 StallRecovery",
    priority = 15,
    condition = lambda fact, _: fact.stalled and fact.clearRoad,
    action = lambda _: Decision(throttleMin = 0.6)
)