"""Necessary angle and native-length gate for the six-spoke flat-core Hat."""

from z3 import And, Or, Real, Solver, Sum, sat, unknown, unsat


ANCHORS = (0, 2, 4, 6, 8, 11)
ANCHOR_ANGLES = (240, 120, 270, 90, 270, 240)
INHERITED_ANGLES = {1: 90, 3: 120, 5: 120, 7: 120, 9: 120, 10: 90, 12: 90}


def variables(prefix):
    return [Real(f"{prefix}_{i}") for i in range(6)]


def merge_flat_corner(angles, lengths, index):
    """Remove a straight vertex and concatenate the two incident side lengths."""
    angles = list(angles)
    lengths = list(lengths)
    lengths[index - 1] += lengths[index]
    angles.pop(index)
    lengths.pop(index)
    return angles, lengths


def congruence_constraints(left, right):
    left_angles, left_lengths = left
    right_angles, right_lengths = right
    alignments = []
    for start in range(5):
        for direction in (1, -1):
            matches = []
            for i in range(5):
                vertex = (start + direction * i) % 5
                side = (vertex - (direction == -1)) % 5
                matches.extend((
                    left_angles[i] == right_angles[vertex],
                    left_lengths[i] == right_lengths[side],
                ))
            alignments.append(And(*matches))
    return Or(*alignments)


def compatibility_gate(core_flat, annular_flat):
    b = Real("b")
    source_lengths = (b, 1, 2, 1, b, b, 1, 1, b, b, 1, 1, b)
    spokes = variables("spoke")
    core_sides = variables("core_side")
    core_angles = variables("core_angle")
    outer_left = variables("outer_left")
    outer_right = variables("outer_right")
    inner_left = variables("inner_left")
    inner_right = variables("inner_right")

    solver = Solver()
    solver.set(timeout=30000)
    solver.add(b > 0, b != 1, *(length > 0 for length in spokes + core_sides))
    solver.add(*(left + right == total for left, right, total in
                 zip(outer_left, outer_right, ANCHOR_ANGLES)))
    solver.add(*(left + right + core == 360 for left, right, core in
                 zip(inner_left, inner_right, core_angles)))
    solver.add(core_angles[core_flat] == 180)

    faces = []
    for i, start in enumerate(ANCHORS):
        next_anchor = (i + 1) % len(ANCHORS)
        end = ANCHORS[next_anchor] or len(source_lengths)
        angles = [
            outer_left[i],
            *(INHERITED_ANGLES[h] for h in range(start + 1, end)),
            outer_right[next_anchor],
            inner_right[next_anchor],
            inner_left[i],
        ]
        lengths = [
            *source_lengths[start:end],
            spokes[next_anchor],
            core_sides[i],
            spokes[i],
        ]
        if start == 8:
            solver.add(angles[annular_flat] == 180)
            angles, lengths = merge_flat_corner(angles, lengths, annular_flat)
        faces.append((angles, lengths))
    faces.append(merge_flat_corner(core_angles, core_sides, core_flat))
    for angles, lengths in faces:
        assert len(angles) == len(lengths) == 5
        solver.add(Sum(angles) == 540, *(And(a > 0, a < 180) for a in angles))

    # Face 0 represents the first class. Try each other face as the second
    # representative and require every remaining face to match one of the two.
    solver.add(Or(*(
        And(*(Or(congruence_constraints(face, faces[0]),
                 congruence_constraints(face, second))
              for i, face in enumerate(faces) if i not in (0, j)))
        for j, second in enumerate(faces) if j != 0
    )))
    result = solver.check()
    detail = ""
    if result == sat:
        detail = str(solver.model())
    if result == unknown:
        detail = solver.reason_unknown()
    return result, detail


if __name__ == "__main__":
    all_unsat = True
    for core_flat in range(6):
        for annular_flat in (0, 3, 4, 5):
            result, detail = compatibility_gate(core_flat, annular_flat)
            print(core_flat, annular_flat, result, detail, flush=True)
            all_unsat = all_unsat and result == unsat
    raise SystemExit(0 if all_unsat else 1)
