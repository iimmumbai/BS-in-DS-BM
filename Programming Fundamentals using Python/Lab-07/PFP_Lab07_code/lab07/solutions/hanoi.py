# Towers of Hanoi: move n disks from source to target, one at a time


def hanoi(n, source, target, spare):
    """Print the moves for n disks, source to target."""
    if n == 0:
        return
    hanoi(n - 1, source, spare, target)
    print(f"disk {n}: {source} -> {target}")
    hanoi(n - 1, spare, target, source)


def count_moves(n):
    """Return the number of moves hanoi makes for n disks.

    >>> count_moves(3)
    7
    >>> count_moves(64)
    18446744073709551615
    """
    if n == 0:
        return 0
    return 2 * count_moves(n - 1) + 1

