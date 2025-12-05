class safeLock:
    def __init__(self):
        self.currentPosition = 50
        self.previousPosition = None
        self.counter = 0

    def turning(self, num, method):
        if method == "L":
            self.currentPosition -= num
        if method == "R":
            self.currentPosition += num
        if self.currentPosition % 100 == 0:
            self.counter += 1

    def turn(self, sequence):
        for operation in sequence:
            num = int(operation[1:]) % 100
            self.turning(num, operation[0])

with open("data.txt", "r") as f:
    data = f.readlines()

Day1Password = safeLock()
Day1Password.turn(data)
print(Day1Password.counter)