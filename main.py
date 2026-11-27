import operator
Operators = {"+":operator.add,"-":operator.sub,"*":operator.mul,"/":operator.truediv}


def parse(line):
    parts = line.split()
    if len(parts) !=3:
        raise ValueError("Invalid input format. Expected: <number> <operator> <number>")
    num1, op, num2 = parts
    if op not in Operators:
        raise ValueError(f"Invalid operator '{op}'. Supported operators are: {', '.join(Operators.keys())}")
    return float(num1), op, float(num2)

def calculate(line):
    try:
        num1, op, num2 = parse(line)
        result = Operators[op](num1, num2)
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except ValueError as e:
        return f"Error: {e}"

def main():
    while True:
        line = input("Enter calculation (or 'exit' to quit): ")
        if line.lower() == 'exit':
            break
        result = calculate(line)
        print(result)

main()
    
