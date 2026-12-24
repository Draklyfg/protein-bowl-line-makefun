"""Write the snack bowl line to the output folder."""

import os


# Final bowl: cool tuna-yogurt salad heaped on cucumber, sharp and smoky.
bowl_line = (
    "Mash 145g tuna with 150g Greek yogurt, 1 tsp mustard, lemon, pickle, "
    "black pepper; heap on cucumber, dust smoked paprika—cool, creamy, "
    "tangy, 42g protein in 4 minutes."
)


def serve() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(bowl_line)


if __name__ == "__main__":
    serve()
