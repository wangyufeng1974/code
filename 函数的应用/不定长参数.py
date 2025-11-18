def func(a, b, *args, **kwargs):
    print(a)
    print(b)
    print(args)
    print(kwargs)


func(1, 2, 3, 4, 5, x = 6, y = 7)
