# Watch the moves for 3 disks
from hanoi import hanoi, count_moves

hanoi(3, "A", "C", "B")
print(count_moves(3), "moves")
