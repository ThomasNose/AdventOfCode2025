class safeLock:
    def __init__(self):
        self.currentPosition = 50
        self.counter = 0
        self.zero = 0

    def turning(self, num, method):
        tmp = self.currentPosition
        for val in range(num):
            if method == "L":
                #[(tmp + 99) % 100 for val in range(num)]
                tmp = (tmp + 99) % 100
            if method == "R":
                #[(tmp + 1) % 100 for val in range(num)]
                tmp = (tmp + 1) % 100 
        
            if tmp == 0:
                self.zero += 1

        if method == "L":
            self.currentPosition -= num
        else:
            self.currentPosition += num
            
        if self.currentPosition % 100 == 0:
            self.counter += 1

    def turn(self, sequence):
        [self.turning(int(operation[1:]), operation[0]) for operation in sequence]

# Example data
#data = ["L68","L30","R48","L5","R60","L55","L1","L99","R14","L82"]

with open("day1\data.txt", "r") as f:
    data = f.readlines()

Day1Password = safeLock()
Day1Password.turn(data)
print(Day1Password.counter)
print(Day1Password.zero)