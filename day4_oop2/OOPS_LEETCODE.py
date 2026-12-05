#LEET CODE 1603. DESIGN PARKING SYSTEM

class ParkingSystem:

    def __init__(self, big, medium, small):
        self.big = big
        self.medium = medium
        self.small = small

    def addCar(self, carType):
        if carType == 1:
            if self.big > 0:
                self.big -= 1
                return True

        elif carType == 2:
            if self.medium > 0:
                self.medium -= 1
                return True

        elif carType == 3:
            if self.small > 0:
                self.small -= 1
                return True

        return False



#LEET CODE 155. MIN STACK

class MinStack(object):

    def __init__(self):
        self.stack=[]
        self.minstack=[]
    def push(self, value):
        self.stack.append(value)
        if len(self.minstack) == 0:
            self.minstack.append(value)
        else:
            self.minstack.append(min(value,self.minstack[-1]))   
    def pop(self):
        self.stack.pop()
        self.minstack.pop()
    def top(self):
        return self.stack[-1]
    def getMin(self):
        return self.minstack[-1]
        