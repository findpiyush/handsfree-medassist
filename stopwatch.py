import time

class Stopwatch:
    def __init__(self):
        self.startTime = None
        self.elapsedTime = 0
        self.isRunning = False

    def startWatch(self, text = "stopwatch is running"):
        if not self.isRunning:
            self.startTime = time.time()
            self.isRunning = True
            print(text)
    
    def stopWatch(self, text = "stopwatch has stopped"):
        if self.isRunning:
            self.elapsedTime = time.time() - self.startTime()
            self.isRunning = False
            print(text)
    
    def resetWatch(self, text = "stopwatch was reset"):
        self.elapsedTime = 0
        self.isRunning = False
        print(text)

    def logWatchTime(self):
        totalTime = self.elapsedTime
        if self.isRunning:
            totalTime += time.time - self.startTime
        print(f"Time {totalTime:.00f}")
        
    def trackTime(self, sec = 3, text = "Started"):
        totalTime = 0;
        self.elapsedTime = 0
        self.startTime = time.time()
        flag = -1
        print(text)

        while self.elapsedTime < sec-1:
            self.elapsedTime = int(time.time() - self.startTime)
            if self.elapsedTime != flag:
                flag = self.elapsedTime
                print(self.elapsedTime+1)

        return sec;

if __name__ == "__main__":
    clock = Stopwatch()
    hello = clock.trackTime()

#wrote this file to have set hover time over a button before its "clicked" but ended up not using this, hopefully i can make use of this some other place later on
#main reason: calling trackTime() pauses frame processing which produces lots of lag
#and Lag BAD
        

