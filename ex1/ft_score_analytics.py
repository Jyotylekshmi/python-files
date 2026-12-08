import sys

argv = sys.argv


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")

    if len(argv) == 1:
        print("No scores provided. Usage:")
        print(" python3 ft_score_analytics.py <score1> <score2> ...\n")
        return

    scores: list[int] = []
    for value in argv[1:]:
        try:
            scores += [int(value)]
        except ValueError:
            print(f"Invalid parameter: '{value}'")

    if not scores:
        print("No scores provided. Usage:")
        print(" python3 ft_score_analytics.py <score1> <score2> ...\n")
        return

    total = sum(scores)
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {total}")
    print(f"Average score: {total / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    ft_score_analytics()
