r = 1


def main():
    print(get_random())
    print(get_random())


def get_random():
    global r
    r = (r * 123456789 + 987654321) % 1000000003
    return r


main()
