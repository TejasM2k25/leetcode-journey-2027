class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        answer = []
        for i in bulbs:
            if i in answer:
                answer.remove(i)
            else:
                answer.append(i)
        answer.sort()
        return answer