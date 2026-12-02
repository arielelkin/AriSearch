"""Enumerate endpoint equalities for a fixed P6/Q6 corner-role cover.

A P side has index 0..5 and a Q side has index 6..11. A partition assigns
one length class to each side. Merging classes can only add legal stars,
so a forbidden star in a minimal partition also excludes every coarsening.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product

ANGLES = (140, 110, 110, 140, 110, 110, 140, 110, 140, 110, 110, 110)
S_STARS = ((1, 2, 6), (4, 5, 8))
Q_SMALL = (7, 9, 10, 11)
IDENTITY = tuple(range(12))


def matchings(corners):
    """Cyclic seam equalities up to rotation and simultaneous reversal."""
    options = set()
    for flips in product((False, True), repeat=3):
        sides = []
        for corner, flip in zip(corners, flips):
            previous = corner // 6 * 6 + (corner - 1) % 6
            sides.append((corner, previous) if flip else (previous, corner))
        pairs = (sorted((sides[i][1], sides[(i + 1) % 3][0])) for i in range(3))
        options.add(tuple(sorted(tuple(pair) for pair in pairs)))
    return options


def merge(partition, equalities):
    labels = list(partition)
    for left, right in equalities:
        first, second = sorted((labels[left], labels[right]))
        if first != second:
            labels = [first if label == second else label for label in labels]
    return tuple(labels)


def partitions_after(partitions, corners):
    options = matchings(corners)
    return {merge(partition, pairs) for partition in partitions for pairs in options}


def feasible_partitions(stars, forbidden):
    partitions = {IDENTITY}
    for star in stars:
        partitions = partitions_after(partitions, star)

    # In a finite quotient using one copy of each corner-role cover, every
    # edge length must occur an even number of times. Check all coarsenings
    # as well: two odd classes could be identified by the polygon metric.
    pending = list(partitions)
    visited = set()
    while pending:
        partition = pending.pop()
        if partition in visited:
            continue
        visited.add(partition)
        if any(all(partition[a] == partition[b] for a, b in pairs) for pairs in forbidden):
            continue
        counts = Counter(partition)
        if all(count % 2 == 0 for count in counts.values()):
            yield partition
        pending.extend(merge(partition, [pair]) for pair in combinations(counts, 2))


def main():
    all_stars = {
        corners: matchings(corners)
        for corners in combinations_with_replacement(range(12), 3)
        if sum(ANGLES[i] for i in corners) == 360
    }
    # Allow every intended T pairing, including pairings from other choices
    # of the two Q corners. This weakens the exclusion test.
    allowed = set(S_STARS)
    for p_large in (0, 3):
        allowed.update((p_large, *pair) for pair in combinations(Q_SMALL, 2))
    forbidden = set().union(*(opts for star, opts in all_stars.items() if star not in allowed))
    # Without the one-copy parity condition this cover has a local witness.
    witness = (0, 1, 2, 3, 4, 5, 0, 3, 5, 3, 10, 2)
    witness_stars = (*S_STARS, (0, 7, 9), (3, 10, 11))

    def legal(pairs):
        return all(witness[a] == witness[b] for a, b in pairs)

    assert all(any(legal(pairs) for pairs in all_stars[star]) for star in witness_stars)
    assert not any(legal(pairs) for pairs in forbidden)
    assert any(count % 2 for count in Counter(witness).values())

    for pair in combinations(Q_SMALL, 2):
        complement = tuple(i for i in Q_SMALL if i not in pair)
        stars = (*S_STARS, (0, *pair), (3, *complement))
        witness = next(feasible_partitions(stars, forbidden), None)
        if witness is not None:
            raise SystemExit(f"Surviving endpoint partition for {stars}: {witness}")
    print("All six T partitions excluded with one P and one Q. A parity-free local witness survives.")


if __name__ == "__main__":
    main()
