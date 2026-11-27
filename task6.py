class MathOperations:
    @staticmethod
    def square(num):
        return num * num

user_input = int(input("Enter a number to square: "))
result = MathOperations.square(user_input)
print("Square of", user_input, ":", result)