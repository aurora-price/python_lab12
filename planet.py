import turtle

class Planet:
    def __init__(self, name: str, radius: float, mass: float, distance: float,
                 x: float, y: float, vel_x: float, vel_y: float, color:str):
        self.__name: str = name
        self.__radius: float = radius
        self.__mass: float = mass
        self.__distance: float = distance
        self.__x: float = x
        self.__y: float = y
        self.__vel_x: float = vel_x
        self.__vel_y: float = vel_y
        self.__t = turtle.Turtle()
        self.__t.color(color)
        self.__t.shape("circle")
        self.__t.penup()
        self.__t.goto(self.__x, self.__y)
        self.__t.pendown()

    def get_mass(self) -> float:
        return self.__mass

    def get_distance(self) -> float:
        return self.__distance

    def get_x_pos(self) -> float:
        return self.__x

    def get_x_vel(self) -> float:
        return self.__vel_x

    def get_y_pos(self) -> float:
        return self.__y

    def get_y_vel(self) -> float:
        return self.__vel_y

    def set_x_vel(self, new_x_vel: float):
        self.__vel_x = new_x_vel

    def set_y_vel(self, new_y_vel: float):
        self.__vel_y = new_y_vel

    def move_to(self, new_x: float, new_y: float):
        self.__x = new_x
        self.__y = new_y
        self.__t.goto(self.__x, self.__y)

    def __str__(self) -> str:
        return f"Planet(name={self.__name}, mass={self.__mass}, x={self.__x}, y={self.__y})"

    def __eq__(self, other):
        return self.__name == other.__name

def main():
    p1 = Planet("EARTH",5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100.0, "Blue")
    p2 = Planet("EARTH",5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100.0, "Blue")
    planets = [p1]
    print(p2 in planets)

if __name__ == '__main__':
        main()