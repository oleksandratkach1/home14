import math


class Vector:
    def __init__(self, components):
        self.components = list(components)

    def __copy__(self):
        return Vector(self.components)

    def __str__(self):
        return f"Vector({self.components})"

    def dim(self):
        return len(self.components)

    def length(self):
        return math.sqrt(sum(x ** 2 for x in self.components))

    def mean(self):
        return sum(self.components) / len(self.components)

    def max_component(self):
        return max(self.components)

    def min_component(self):
        return min(self.components)


def parse_file(filename):
    vectors = []
    with open(filename, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if parts:
                vectors.append(Vector([float(x) for x in parts]))
    return vectors


def solve(filename):
    print(f"\n{'=' * 60}")
    print(f"  Файл: {filename}")
    print(f"{'=' * 60}")

    vectors = parse_file(filename)
    if not vectors:
        print("  Векторів не знайдено.")
        return

    print(f"  Знайдено векторів: {len(vectors)}")

    # Найбільша розмірність (при рівних — найменша довжина)
    max_dim = max(v.dim() for v in vectors)
    candidates = [v for v in vectors if v.dim() == max_dim]
    best_dim = min(candidates, key=lambda v: v.length())
    print(f"\n  ► Найбільша розмірність ({max_dim}), найменша довжина:")
    print(f"    {best_dim}  |  довжина={best_dim.length():.4f}")

    # Найбільша довжина (при рівних — найменша розмірність)
    max_len = max(v.length() for v in vectors)
    candidates = [v for v in vectors if math.isclose(v.length(), max_len)]
    best_len = min(candidates, key=lambda v: v.dim())
    print(f"\n  ► Найбільша довжина ({max_len:.4f}), найменша розмірність:")
    print(f"    {best_len}  |  розмірність={best_len.dim()}")

    # Середня довжина
    avg_len = sum(v.length() for v in vectors) / len(vectors)
    print(f"\n  ► Середня довжина: {avg_len:.4f}")

    # Кількість векторів з довжиною > середньої
    count_above = sum(1 for v in vectors if v.length() > avg_len)
    print(f"\n  ► Векторів з довжиною > середньої: {count_above}")

    # Макс. найбільша компонента (при рівних — менша найменша)
    max_max = max(v.max_component() for v in vectors)
    candidates = [v for v in vectors if math.isclose(v.max_component(), max_max)]
    best_max = min(candidates, key=lambda v: v.min_component())
    print(f"\n  ► Макс. найбільша компонента ({max_max}):")
    print(f"    {best_max}")

    # Мін. найменша компонента (при рівних — більша найбільша)
    min_min = min(v.min_component() for v in vectors)
    candidates = [v for v in vectors if math.isclose(v.min_component(), min_min)]
    best_min = max(candidates, key=lambda v: v.max_component())
    print(f"\n  ► Мін. найменша компонента ({min_min}):")
    print(f"    {best_min}")


def test(input_file_path, output_file_path):
    vectors = parse_file(input_file_path)
    with open(output_file_path, "w", encoding="utf-8") as f:
        if not vectors:
            print("None are found", file=f)
            return

        max_dim = max(v.dim() for v in vectors)
        candidates = [v for v in vectors if v.dim() == max_dim]
        best_dim = min(candidates, key=lambda v: v.length())

        max_len = max(v.length() for v in vectors)
        candidates = [v for v in vectors if math.isclose(v.length(), max_len)]
        best_len = min(candidates, key=lambda v: v.dim())

        avg_len = sum(v.length() for v in vectors) / len(vectors)
        count_above = sum(1 for v in vectors if v.length() > avg_len)

        max_max = max(v.max_component() for v in vectors)
        candidates = [v for v in vectors if math.isclose(v.max_component(), max_max)]
        best_max = min(candidates, key=lambda v: v.min_component())

        min_min = min(v.min_component() for v in vectors)
        candidates = [v for v in vectors if math.isclose(v.min_component(), min_min)]
        best_min = max(candidates, key=lambda v: v.max_component())

        print(f"Max dimension vector (dim={best_dim.dim()}, length={best_dim.length():.4f}): {best_dim}", file=f)
        print(f"Max length vector (length={best_len.length():.4f}, dim={best_len.dim()}): {best_len}", file=f)
        print(f"Average length: {avg_len:.4f}", file=f)
        print(f"Vectors above average length: {count_above}", file=f)
        print(f"Max max-component vector (max={best_max.max_component()}): {best_max}", file=f)
        print(f"Min min-component vector (min={best_min.min_component()}): {best_min}", file=f)


test("input01.txt", "output01.txt")
test("input02.txt", "output02.txt")
test("input03.txt", "output03.txt")