import numpy as np

class TriangleElement:

    def __init__(self, node1, node2, node3):

        #Store coordinates

        self.coordinates = np.array(
            [node1, node2, node3]
        )

        self.area = self.calculate_area()

        self.stiffness_matrix = self.calculate_stiffness_matrix()

    def calculate_area(self):

        x_1, y_1 = self.coordinates[0]

        x_2, y_2 = self.coordinates[1]

        x_3, y_3 = self.coordinates[2]

        #Use the formula for the determinant of a 3x3 matrix
        area = 0.5 * abs((x_2*y_3 - y_2*x_3 - x_1*(y_3-y_2) + y_1*(x_3 - x_2)))

        return area 
    
    def calculate_stiffness_matrix(self):

        x1, y1 = self.coordinates[0]
        x2, y2 = self.coordinates[1]
        x3, y3 = self.coordinates[2]

        #Define coefficients like in theory.md
        b1 = y2 - y3
        c1 = x3 - x2

        b2 = y3 - y1
        c2 = x1 - x3

        b3 = y1 - y2
        c3 = x2 - x1

        K = np.array(
            [[b1**2 + c1**2, b1*b2 + c1*c2, b1*b3 + c1*c3],
            [b1*b2 + c1*c2, b2**2 + c2**2, b2*b3 + c2*c3],
            [b1*b3 + c1*c3, b2*b3 + c2*c3, b3**2 + c3**2]]
            )/(4*self.area)

        return K

trojkat = TriangleElement((0,0), (1,0), (1,1))

print(trojkat.calculate_stiffness_matrix())