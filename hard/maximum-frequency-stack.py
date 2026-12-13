class FreqStack:
    # we store a stack per frequency tier
    # 2 hashmaps; one that says the frequency of each element, one that has a stack for each frequency

    def __init__(self):
        self.history = defaultdict(int) # (element, freq)
        self.freqstacks = defaultdict(list) # (freq, [stack of elements])
        self.curr_freq = 0

    def push(self, val: int) -> None:
        self.history[val] += 1
        self.curr_freq = max(self.curr_freq, self.history[val])
        self.freqstacks[self.history[val]].append(val)

    def pop(self) -> int:
        element = self.freqstacks[self.curr_freq].pop()
        self.history[element] -= 1
        if len(self.freqstacks[self.curr_freq]) == 0:
            self.curr_freq -= 1
        return element


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()