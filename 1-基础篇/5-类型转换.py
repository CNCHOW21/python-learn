num_str = str(11)
print(num_str)
print(type(num_str))

float_str = str(3.14)
print(float_str)
print(type(float_str))


int_str = int("11")
print(type(int_str))

float_str = float("13.14")
print(type(float_str), float_str)


# int_str = int("11.11") # ValueError: invalid literal for int() with base 10: '11.11'
# print(type(int_str), int_str)

int_str = int(11.11)
print(type(int_str), int_str)