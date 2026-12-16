import numpy as np
from numpy.typing import NDArray

rng: np.random.Generator = np.random.default_rng(42)


if __name__ == "__main__":

    lower_bound: int = int(input("Enter the lower bound:"))

    upper_bound: int = int(input("Enter the upper bound:"))

    random_array: NDArray = rng.integers(lower_bound, upper_bound, size=20)

    print(random_array.mean())

    print(np.max(random_array))

    print(random_array)