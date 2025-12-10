class Solution:

    class Router:

        def __init__(self, memoryLimit):
            self.memoryLimit = memoryLimit
            self.packets = []
            self.packetSet = set()

        def addPacket(self, source, destination, timestamp):
            packet = (source, destination, timestamp)
            if packet in self.packetSet:
                return False
            if len(self.packets) >= self.memoryLimit:
                oldest_packet = self.packets.pop(0)
                self.packetSet.remove(oldest_packet)
            self.packets.append(packet)
            self.packetSet.add(packet)
            return True

        def forwardPacket(self):
            if not self.packets:
                return []
            packet = self.packets.pop(0)
            self.packetSet.remove(packet)
            return list(packet)

        def getCount(self, destination, startTime, endTime):
            count = 0
            for source, dest, timestamp in self.packets:
                if dest == destination and startTime <= timestamp <= endTime:
                    count += 1
            return count