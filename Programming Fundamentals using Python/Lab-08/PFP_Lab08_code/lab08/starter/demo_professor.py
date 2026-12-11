# A scripted game of Little Professor, shown as if typed
import builtins
import random

import professor

random.seed(2026)
plan = iter(["4", "two", "1", "wrong", "cat", "right", "wrong", "wrong", "wrong"]
            + ["right"] * 8)


def fake_input(prompt):
    step = next(plan)
    if "+" in prompt:                    # a sum: answer it right or wrong
        x, y = prompt.split(" = ")[0].split(" + ")
        total = int(x) + int(y)
        answer = {"right": total, "wrong": total + 1}.get(step, step)
    else:
        answer = step
    print(prompt + str(answer))
    return str(answer)


builtins.input = fake_input
professor.main()
