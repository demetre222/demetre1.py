from functools import wraps


def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"ფუნქცია '{func.__name__}' გამოძახებულია {wrapper.calls}-ჯერ.")
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def greet(name):
    return f"გამარჯობა, {name}!"


print(greet("ნიკა"))
print(greet("მარიამი"))
print(f"სულ გამოძახებების რაოდენობა: {greet.calls}")