def calculate(command):
    command = command.lower()

    command = command.replace("calculate", "")
    command = command.replace("plus", "+")
    command = command.replace("minus", "-")
    command = command.replace("multiplied by", "*")
    command = command.replace("times", "*")
    command = command.replace("x", "*")
    command = command.replace("divided by", "/")

    command = command.strip()

    try:
        result = eval(command)
        return result

    except Exception:
        return None