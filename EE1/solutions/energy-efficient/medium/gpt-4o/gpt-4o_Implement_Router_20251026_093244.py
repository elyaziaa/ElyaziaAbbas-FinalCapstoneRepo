class Solution:
    from collections import deque

    class Router:
        def __init__(self, memoryLimit):
            self.memoryLimit = memoryLimit
            self.packets = deque()
            self.packet_set = set()

        def addPacket(self, source, destination, timestamp):
            packet = (source, destination, timestamp)
            if packet in self.packet_set:
                return False
            if len(self.packets) >= self.memoryLimit:
                oldest_packet = self.packets.popleft()
                self.packet_set.remove(oldest_packet)
            self.packets.append(packet)
            self.packet_set.add(packet)
            return True

        def forwardPacket(self):
            if not self.packets:
                return []
            packet = self.packets.popleft()
            self.packet_set.remove(packet)
            return list(packet)

        def getCount(self, destination, startTime, endTime):
            count = 0
            for source, dest, timestamp in self.packets:
                if dest == destination and startTime <= timestamp <= endTime:
                    count += 1
            return count
