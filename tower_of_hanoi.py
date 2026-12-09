"""Recursive Tower of Hanoi starter."""


def tower_of_hanoi(n, source, auxiliary, destination):
    if n < 1:
        raise ValueError("Number of disks must be at least 1.")
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)


if __name__ == "__main__":
    disks = int(input("Enter number of disks: "))
    tower_of_hanoi(disks, "A", "B", "C")
