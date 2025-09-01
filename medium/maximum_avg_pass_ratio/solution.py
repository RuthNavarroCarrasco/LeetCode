class Solution:
    def checkConstraints(self, classes: list[list[int]]) -> bool:
        n = len(classes)
        if not (1 <= n <= 10**5):
            raise ValueError(f"classes.length fuera de rango: {n}")

        for index, schoolClass in enumerate(classes):
            if not (isinstance(schoolClass, (list, tuple)) and len(schoolClass) == 2):
                raise ValueError(f"classes[{index}] no es par [passI, totalI]: {schoolClass}")

            passI, totalI = schoolClass

            if not (isinstance(passI, int) and isinstance(totalI, int)):
                raise ValueError(f"classes[{index}] debe contener enteros: {schoolClass}")

            if not (1 <= passI <= totalI <= 10**5):
                raise ValueError(
                    f"classes[{index}] viola 1 <= passI <= totalI <= 1e5: {schoolClass}"
                )

        return True
        
    def averagePassRatio(self, classes: list[list[int]]) -> float:
        """Calculates the average pass ratio"""
        passRatios = map(lambda c: c[0] / c[1], classes)  # passedStudents / totalStudents
        return sum(passRatios) / len(classes)
        
    def maxAverageRatio(self, classes: list[list[int]], extraStudents: int) -> float:
        self.checkConstraints(classes)
        i = 0
        maxRatio = 0.0
        # print("Initial classes: ", classes)
        while i < len(classes):
            # copia superficial de sublistas para evitar aliasing
            modifiedClasses = [c[:] for c in classes]

            modifiedClasses[i][0] = classes[i][0] + extraStudents
            modifiedClasses[i][1] = classes[i][1] + extraStudents

            optimalRatio = self.averagePassRatio(modifiedClasses)

            if maxRatio < optimalRatio:
                maxRatio = optimalRatio

            i += 1
        
        return maxRatio
