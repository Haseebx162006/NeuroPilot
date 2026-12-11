from common.domain.constants import HALF_TRACK_WIDTH, OBSTACLE_RADIUS
from common.domain.domain.SensorReading import SensorReading
from environment.racing_env import RacingEnv
from planning.Planner import getSteerBias
from symbolic.rule.Decision import Decision
from symbolic.rule.Rule import Rule
from typing import Callable

def ObstacleDetourAction(
    racingEnvironment: RacingEnv,
    sensorReading: SensorReading,
    steeringBiasLogic: Callable[[], float]
) -> Decision:
    decision = Decision()

    decision.steerBias = steeringBiasLogic(
        carXCord = racingEnvironment.car.x,
        carYCord = racingEnvironment.car.y,
        carDirection = racingEnvironment.car.heading,
        obstacles = racingEnvironment.obstacles,
        obstacleRadius = OBSTACLE_RADIUS,
        trackHalfWidth = HALF_TRACK_WIDTH,
        lateralOffset = sensorReading.lateralOffset
    )

    return decision

ObstacleDetour = Rule(
    id = "R7 ObstacleDetour",
    priority = 65,
    condition = lambda fact, _: fact.obstacleAhead and not fact.obstacleClose,
    action = lambda fact, sensor, racingEnvironment: ObstacleDetourAction(racingEnvironment, sensor, getSteerBias)
)