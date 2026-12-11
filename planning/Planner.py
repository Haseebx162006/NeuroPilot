from math import atan2, cos, hypot, sin
from common.domain.constants import HALF_TRACK_WIDTH, OBSTACLE_RADIUS
from planning.AStar import aStar, euclideanDistance, getNextPositionsAndWeight

Point = tuple[int, int]
Obstacles = list[tuple[float, float, float]]

def getSteerBias(
    carXCord: float,
    carYCord: float,
    carDirection: float,
    obstacles: Obstacles,
    obstacleRadius: float = OBSTACLE_RADIUS,
    trackHalfWidth: float = HALF_TRACK_WIDTH,
    lateralOffset: float = 0.0
) -> float:

    # dividing world into 1m by 1m block
    # Pdf says to look 20 meter ahead so 20 col
    # Track is 12 meter wide from -6 to 6
    cellSize: float = 1.0
    cols: int = int(20 * 1 / cellSize) 
    rows = int(12 * 1 / cellSize)
    midRow = rows // 2

    grid = createTrackBoundaryGrid(trackHalfWidth, lateralOffset, cellSize, cols, rows, midRow)
    grid = addObstaclesToGrid(carXCord, carYCord, carDirection, obstacles, obstacleRadius, cellSize, cols, rows, midRow, grid)

    start: Point = (0, midRow)
    goal: Point = (cols - 1, midRow)

    grid[start[1]][start[0]] = 0
    grid[goal[1]][goal[0]] = 0

    path, _ = aStar(
        neighbours = lambda position: getNextPositionsAndWeight(position, grid),
        start = start,
        goal = goal,
        heuristic = lambda position: euclideanDistance(position, goal),
    )

    if len(path) < 2:
        return 0.0

    return calculateSteerBias(cellSize, midRow, path)

def calculateSteerBias(cellSize: float, midRow: int, path: list[tuple[Point, float]]):
    # Look 3 meters ahead on the path and convert to steer bias
    targetPos = path[min(3, len(path) - 1)][0]
    targetXPos = targetPos[0] * cellSize
    targetyPos = (targetPos[1] - midRow) * cellSize

    angle = atan2(targetyPos, max(targetXPos, 0.1))

    return max(-1.0, min(1.0, angle / 0.5))

def addObstaclesToGrid(
    carXPos: float, 
    carYPos: float, 
    carDirection: float, 
    obstacles: Obstacles, 
    obstacleRadius: float,
    cellSize: float, 
    cols: int, 
    rows: int, 
    midRow: int, 
    grid: list
):
    for obstacleCol, obstacleRow, obstacleSize in obstacles:
        xDifference = obstacleCol - carXPos
        yDifference = obstacleRow - carYPos
        
        xPos = xDifference * cos(-carDirection) - yDifference * sin(-carDirection)
        yPos = xDifference * sin(-carDirection) + xDifference * cos(-carDirection)

        safeRadius = obstacleSize + obstacleRadius

        for row in range(rows):
            for col in range(cols):

                columnXPos = col * cellSize
                columnYPos = (row - midRow) * cellSize

                if hypot(columnXPos - xPos, columnYPos - yPos) <= safeRadius:
                    grid[row][col] = 1

    return grid

def createTrackBoundaryGrid(trackHalfWidth, lateralOffset, cellSize, cols, rows, midRow):
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for row in range(rows):
        yPos = (row - midRow) * cellSize

        if abs(yPos + lateralOffset) > (trackHalfWidth - 0.8):
            for col in range(cols):
                grid[row][col] = 1

    return grid
