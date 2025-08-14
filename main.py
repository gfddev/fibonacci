def main():
    for x in range(0, 25):
        print("fibonacci number {}: {}".format(x,fibonacci(x)))

def fibonacci(n):
    # this is a recursive function.  recursive functions call themselves to get the answer.
    # When you have a recursive function, there needs to be a "finish" to the function, which is what
    # this if-then below is.  if n is 1, or n is 0, we return what we put in, which cancels the recursion.
    if n <= 1:
        return n

    # we recurse further and further down into the fibonacci sequence, sequentially adding the previous and second
    # previous value, until the function sees that n is less than or equal to zero, where it then returns n.
    return fibonacci(n - 1) + fibonacci(n - 2)

if __name__ == "__main__":
    main()
