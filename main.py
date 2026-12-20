import os


EVEN_LAST = frozenset((48, 50, 52, 54, 56))


def solve(data):
    total = 0
    cache = {}
    for token in data.split():
        if token[-1] not in EVEN_LAST:
            continue
        square = cache.get(token)
        if square is None:
            value = int(token)
            square = value * value
            if len(cache) < 100000:
                cache[token] = square
        total += square
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    for name in names:
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(solve(data)).encode()
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as handle:
            handle.write(answer + b"\n")


if __name__ == "__main__":
    main()
