
def func(fx,value):
    return value+fx(value)

cube=lambda x:x*x*x

print(func(cube,2))
