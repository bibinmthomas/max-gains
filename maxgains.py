"""max-gains: estimate a one-rep max from a set you actually lifted."""

import argparse


def epley(weight, reps):
    """Estimated one-rep max (Epley): weight * (1 + reps / 30)."""
    if weight <= 0 or reps < 1:
        raise ValueError("weight must be positive and reps at least 1")
    return weight if reps == 1 else weight * (1 + reps / 30)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Estimate your one-rep max.")
    parser.add_argument("weight", type=float, help="weight lifted")
    parser.add_argument("reps", type=int, help="reps completed")
    args = parser.parse_args(argv)
    print(f"Estimated 1RM: {epley(args.weight, args.reps):.1f}")


if __name__ == "__main__":
    main()
