class Solution:

    class Router:

        def __init__(self, memoryLimit):
            self.memoryLimit = memoryLimit
            self.packets = []

        def addPacket(self, source, destination, timestamp):
            if len(self.packets) == self.memoryLimit:
                self.packets.pop(0)
            for packet in self.packets:
                if packet[0] == source and packet[1] == destination and packet[2] == timestamp:
                    return False
            self.packets.append([source, destination, timestamp])
            return True

        def forwardPacket(self):
            if self.packets:
                return self.packets.pop(0)
            return []

        def getCount(self, destination, startTime, endTime):
            count = 0
            for packet in self.packets:
                if packet[1] == destination and startTime <= packet[2] <= endTime:
                    count += 1
            return count