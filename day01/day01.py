from collections import Counter
import math

day="01"
input="prod"
inputfile=input+"input.txt"
solution1=0
solution2=0
with open(inputfile, "r", encoding="utf-8") as inputdata:
  data=[line.rstrip("\r\n") for line in inputdata]
print(data)
def puzzle01():
  print("Puzzle 1")
  counts=Counter()

  for line in data:
    report=line.split()
    counts.update(report)

    #print("left: {}, right: {} -> {}".format(left,right,nr))
  elements=counts.most_common(3)
  solution1=math.prod([int(x[0]) for x in elements])
  return solution1

def puzzle02():
  print("Puzzle 2")
  solution2=0
  counts=Counter()

  for line in data:
    report=line.split()
    counts.update(report)

    #print("left: {}, right: {} -> {}".format(left,right,nr))
  elements=sorted(counts.items(), key = lambda element: element[1])[:3]
  solution2=math.prod([int(x[0]) for x in elements])
  return solution2  

solution1=puzzle01()
solution2=puzzle02()
print("solution 01: {}".format(solution1))
print("solution 02: {}".format(solution2))