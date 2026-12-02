from collections import Counter
import math

day="02"
input="prod"
inputfile=input+"input.txt"
solution1=0
solution2=0
basepattern="roygbv"
with open(inputfile, "r", encoding="utf-8") as inputdata:
  data=[line.rstrip("\r\n") for line in inputdata]
data=data[0]
print(data)
def distance_between(startpoint, nextpoint):
  distance = (basepattern.index(nextpoint) - basepattern.index(startpoint)) % len(basepattern)
  return distance or len(basepattern)

def puzzle01():
  print("Puzzle 1")
  solution1=0
  startpoint=basepattern[0]
  for step, nextpoint in enumerate(data, start=1):
    #print(basepattern.index(nextpoint),basepattern.index(startpoint))
    start_index = basepattern.index(startpoint)
    distance = distance_between(startpoint, nextpoint)
    route = [startpoint]
    route.extend(
      basepattern[(start_index + offset) % len(basepattern)]
      for offset in range(1, distance + 1)
    )
    solution1 += distance
    print("Schritt {}: {} | Distanz: {} | Summe: {}".format(
      step, " -> ".join(route), distance, solution1
    ))
    startpoint=nextpoint
  return solution1

def puzzle02():
  print("Puzzle 2")
  solution2=0
  remaining = Counter(data)
  startpoint = basepattern[0]
  rearranged = []

  for step in range(1, len(data) + 1):
    nextpoint = max(
      (color for color, count in remaining.items() if count > 0),
      key=lambda color: distance_between(startpoint, color),
    )
    distance = distance_between(startpoint, nextpoint)
    start_index = basepattern.index(startpoint)
    route = [startpoint]
    route.extend(
      basepattern[(start_index + offset) % len(basepattern)]
      for offset in range(1, distance + 1)
    )
    solution2 += distance
    rearranged.append(nextpoint)
    remaining[nextpoint] -= 1
    print("Schritt {}: {} | Anweisung: {} | Distanz: {} | Summe: {}".format(
      step, " -> ".join(route), nextpoint, distance, solution2
    ))
    startpoint = nextpoint

  print("Umgeordnetes Programm: {}".format("".join(rearranged)))
  return solution2  

solution1=puzzle01()
solution2=puzzle02()
print("solution 01: {}".format(solution1))
print("solution 02: {}".format(solution2))