"""
Workshop No. 7 - Meta programming (Reflection) - Python
Run each part and take a screenshot of its output for the report.
"""
from math import sqrt


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------
# PART 1 : type() function
# ----------------------------------------------------------------
section("1.1 type() on basic values")
a = 12
b = 13.57
c = True
d = 12 + 3j

print(type(a))   # <class 'int'>
print(type(b))   # <class 'float'>
print(type(c))   # <class 'bool'>
print(type(d))   # <class 'complex'>

section("1.2 type() on str / list / tuple")
mystr = 'Salam Alykom!'
mylist = [1, 2, 3, 4, 5, 6, 7]
mytuple = (80, 'TD', 15, 'Cours')

print(type(mystr))
print(type(mylist))
print(type(mytuple))

section("1.3 Comparing types")
my_tuple = (10, 'Hello', 45, 'Hi')
my_dict = {1: 'One', 2: 'Two', 3: 'Three'}

if type(my_tuple) is not type(my_dict):
    print("Both variables have different object types.")
else:
    print("Same object type")

section("1.4 type() with 3 arguments (dynamic class creation)")
a = type('Test', (object,), dict(x='Hello', y=10, z='World'))

print(type(a))   # <class 'type'>  -> 'a' is a class, its type is 'type'
print(vars(a))   # attributes x, y, z + internal ones

# creating an object from the dynamically created class
obj = a()
print(obj.x, obj.y, obj.z)

section("1.5 Application: calculate() with type checking")


def calculate(x, y, op='sum'):
    if not (isinstance(x, int) and isinstance(y, int)):
        print(f'Invalid Types of Arguments - x:{type(x)}, y:{type(y)}')
        raise TypeError('Incompatible types of arguments, must be integers')
    if op == 'diff':
        return x - y
    if op == 'mult':
        return x * y
    # default is sum
    return x + y


print(calculate(4, 5))
print(calculate(4, 5, 'diff'))
print(calculate(4, 5, 'mult'))
try:
    calculate(4, 5.5)            # real number -> error with the old version
except TypeError as e:
    print("TypeError:", e)

# ---- IMPROVED version: integers AND real numbers -------------
def calculate_v2(x, y, op='sum'):
    # bool is a subclass of int, we reject it explicitly
    valid = (int, float)
    if (not isinstance(x, valid) or not isinstance(y, valid)
            or isinstance(x, bool) or isinstance(y, bool)):
        print(f'Invalid Types of Arguments - x:{type(x)}, y:{type(y)}')
        raise TypeError('Incompatible types of arguments, must be int or float')
    if op == 'diff':
        return x - y
    if op == 'mult':
        return x * y
    return x + y


print("--- improved version ---")
print(calculate_v2(4, 5))
print(calculate_v2(4.5, 5))
print(calculate_v2(4.5, 2.5, 'mult'))
print(calculate_v2(10, 2.5, 'diff'))
try:
    calculate_v2("4", 5)
except TypeError as e:
    print("TypeError:", e)

# ----------------------------------------------------------------
# PART 2 : isinstance()
# ----------------------------------------------------------------
section("2.1 isinstance() with standard types")
int_1 = 7
str_1 = "Learn Python"
list_3 = [2, 4, 6]

print("Is int_1 an integer?" + str(isinstance(int_1, int)))
print("Is int_1 a string?" + str(isinstance(int_1, str)))
print("Is str_1 a string?" + str(isinstance(str_1, str)))
print("Is list_1 an integer?" + str(isinstance(list_3, int)))
print("Is list_1 a list?" + str(isinstance(list_3, list)))

# test if its types is in a list
print("Is int_1 integer or list or string?"
      + str(isinstance(int_1, (list, str, int))))
print("Is list_1 string or tuple?"
      + str(isinstance(list_3, (str, tuple))))

section("2.2 isinstance() with a user class")


class Test1:
    a = 6


testInstance = Test1()

print(isinstance(testInstance, Test1))
print(isinstance(testInstance, (list, tuple)))
print(isinstance(testInstance, (list, tuple, Test1)))

# ----------------------------------------------------------------
# PART 3 : vars()
# ----------------------------------------------------------------
section("3. vars() function")


class Student:
    def __init__(self, name='Leo', age=22, course='MBA', city='Mumbai'):
        self.Name = name
        self.Age = age
        self.Course = course
        self.City = city


obj = Student()
print('Dictionary output is:', vars(obj))

obj2 = Student("Samir", 22, "MBA", "Bouira")
print('Dictionary output is:', vars(obj2))

# ----------------------------------------------------------------
# PART 4 : dir()
# ----------------------------------------------------------------
section("4.1 dir() of a module")
import random
print("The random library's contents are as follows::")
print(dir(random))

section("4.2 dir() of a variable")
number = [1, 2, 3]
print(dir(number))

section("4.3 Re-test with list, dict, float and WITHOUT parameters")
print("dir(list)  :", dir(list))
print("dir(dict)  :", dir(dict))
print("dir(float) :", dir(float))
x_demo = 5
y_demo = "hi"
print("dir() without parameter (names in current scope):")
print([n for n in dir() if not n.startswith('__')][:15], "...")

section("4.4 dir() of a class")


class Student2():
    def __init__(self, x):
        # NOTE: in the sheet __init__ has 'return self.x'. __init__ must
        # return None, so we store the value instead of returning it.
        self.x = x


# Calling function
att = dir(Student2)
print(att)

section("4.5 Customizing dir() with __dir__")


class Student3():
    def __init__(self, x):
        self.x = x

    def __dir__(self):
        return [10, 20, 30]


s = Student3(1)
att = dir(s)
print(att)

# ----------------------------------------------------------------
# PART 5 : Extracting Python class details
# ----------------------------------------------------------------
section("5. __class__, __bases__, __dict__, __doc__")


class Data:
    """Data Class"""
    d_id = 10


class SubData(Data):
    """SubData Class"""
    sd_id = 20


print(Data.__class__)
print(Data.__bases__)
print(Data.__dict__)
print(Data.__doc__)

print(SubData.__class__)
print(SubData.__bases__)
print(SubData.__dict__)
print(SubData.__doc__)

# ----------------------------------------------------------------
# PART 6 : Dynamic modification of attributes
# ----------------------------------------------------------------
section("6.1 Adding attributes dynamically")


class A:
    pass


# Dynamic adding of attribute to class A
A.x = 1
a = A()

# Dynamic adding of attribute to object a
a.y = 2

print("Attributes of class A: ", vars(A))
print("Attributes of instance a: ", vars(a))

section("6.2 Adding a method (__init__) dynamically with setattr")


def init(self):          # the function and argument can have any name
    self.x = 1


class A:
    pass


setattr(A, '__init__', init)
a = A()
print(a.x)

section("6.3 Modifying the __code__ attribute of a function")


def test():
    return "Test old code"


print(test())
# test.__code__ = (lambda x : print("Hello", x)).__code__   (sheet comment)
test.__code__ = (lambda: "Test new code").__code__
print(test())

# ----------------------------------------------------------------
# PART 7 : __call__ method
# ----------------------------------------------------------------
section("7.1 __call__ method")


class Product:
    def __init__(self):
        print("Instance Created")

    # Defining __call__ method
    def __call__(self, a, b):
        print(a * b)


# Instance created
ans = Product()

# __call__ method will be called
ans(10, 20)

section("7.2 callable() function")
print("Is str callable? ", callable(str))    # str class
print("Is len callable? ", callable(len))    # len function
print("Is list callable? ", callable(list))  # list class

num = 10
print("Is variable callable? ", callable(num))

section("7.3 callable() - script 1 (without __call__)")


class student:
    def greet(self):
        print("Hello there")


std = student()
print("Is student class callable? ", callable(student))
print("Is student.greet() callable? ", callable(std.greet))
print("Is student instance callable? ", callable(std))

section("7.4 callable() - script 2 (with __call__)")


class student:
    def greet(self):
        print("Hello there")

    def __call__(self):
        print("Hello, I am a student.")


std = student()
print("Is student instance callable? ", callable(std))
print(std())     # prints the message, then None (return value of __call__)

# ----------------------------------------------------------------
# PART 8 : Application - ComplexIt
# ----------------------------------------------------------------
section("8. Application: ComplexIt class")


class ComplexIt(object):
    def __init__(self, real, imag=0.0):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexIt(self.real + other.real,
                         self.imag + other.imag)

    def __sub__(self, other):
        return ComplexIt(self.real - other.real,
                         self.imag - other.imag)

    def __mul__(self, other):
        return ComplexIt(self.real * other.real - self.imag * other.imag,
                         self.imag * other.real + self.real * other.imag)

    def __truediv__(self, other):
        # short forms
        sr, si, orl, oi = self.real, self.imag, other.real, other.imag
        r = float(orl ** 2 + oi ** 2)
        return ComplexIt((sr * orl + si * oi) / r, (si * orl - sr * oi) / r)

    def __abs__(self):
        return sqrt(self.real ** 2 + self.imag ** 2)

    def __neg__(self):
        # defines -c (c is ComplexIt)
        return ComplexIt(-self.real, -self.imag)

    def __eq__(self, other):
        return self.real == other.real and self.imag == other.imag

    def __ne__(self, other):
        return not self.__eq__(other)

    def __str__(self):
        return '(%g, %g)' % (self.real, self.imag)

    def __repr__(self):
        return 'ComplexIt' + str(self)

    def __pow__(self, power):
        raise NotImplementedError(
            'self**power is not yet impl. for ComplexIt')

    def _illegal(self, op):
        print('illegal operation "%s" for ComplexIt numbers' % op)

    def __gt__(self, other): self._illegal('>')
    def __ge__(self, other): self._illegal('>=')
    def __lt__(self, other): self._illegal('<')
    def __le__(self, other): self._illegal('<=')


if __name__ == '__main__':
    a = ComplexIt(1, 5)
    b = ComplexIt(3, 2)

    # usual operations
    print(a)
    print(b)
    print(a + b)
    print(a - b)
    print(a * b)
    print(a / b)
    print(a <= b)

    # addition with integer / float
    x = a + 4.5
    y = a + ComplexIt(4.5, 0)
    print(x, y, x == y)

    # extra tests (optional, for the report)
    print("abs(a) =", abs(a))
    print("-a     =", -a)
    print("repr(a)=", repr(a))
    print("a == b :", a == b, "| a != b :", a != b)
    try:
        a ** 2
    except NotImplementedError as e:
        print("NotImplementedError:", e)