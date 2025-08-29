## reading a text file and storing each line in a list
# Open the file in read mode and read all lines into a list

# file = open('file.txt', 'r')
# f = file.readlines()
# new = []
# for line in f:
#     # if line + '\n':
#     #    new.append(line[:-1])
#  # Check if the line is not empty
#         new.append(line.strip())  # Append the stripped line to new list

# print(new)       


# ## writing into a text file
# file = open('file.txt', 'w')
# # Write some lines to the file
# file.write("Hello, World! \n")
# file.write("This is a new line.\n")
# file.write("Another line of text.\n")

# file.close()  # Close the file after writing


## creating a class and instantiating an object
# Define a class named Dog with attributes and methods
# class Dog(object):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def bark(self):
#         print(f"{self.name} says Woof!")
    
# bruno = Dog("bruno", 2) 
# bruno.bark()  

# class Cat(Dog):
#     def __init__(self, name, age, color):
#         super().__init__(name, age)
#         self.color = color
#     def meow(self):
#         print(f"{self.name} says Meow!")    

# kitten = Cat("kitten", 1, "black")
# kitten.meow()

class point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        self.coords = (self.x, self.y)

    def move(self,x, y):
        self.x += x
        self.y += y 

    def __add__(self, p):
        return point(self.x + p.x, self.y + p.y)
    
    def __sub__(self, p):
        return point(self.x - p.x, self.y - p.y)
    
    def __mul__(self, p):
        return point(self.x * p.x, self.y * p.y)
    
    def __str__(self):
        return f"Point({self.x}, {self.y})"    


p1 = point(2, 3)
p2 = point(5, 7)
p3 = point(8, 12)
p4 = point(5, 3)
p1.move(3, 2)
p2.move(1, -1)
print(p1 + p2)  # Should print the coordinates of the new point after addition
print(p3 - p4)  # Should print the coordinates of the new point after subtraction

