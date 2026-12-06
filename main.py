import sys


def main():
    lines = sys.stdin.read().splitlines()

    if not lines:
        return

    n = int(lines[0])
    results = []

    def process_case(i):
        if i >= n:
            return

        x = int(lines[1 + 2 * i])
        values = list(map(int, lines[2 + 2 * i].split()))

        if len(values) != x:
            results.append(-1)
        else:
            total = sum(
                map(
                    lambda y: y ** 4,
                    filter(lambda y: y <= 0, values)
                )
            )
            results.append(total)

        process_case(i + 1)

    process_case(0)
    sys.stdout.write("\n".join(map(str, results)))


if __name__ == "__main__":
    main()
