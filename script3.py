def number(prompt, minimum=0, maximum=float("inf"), whole=False):
    while True:
        try:
            if whole:
                value = int(input(prompt))
            else:
                value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
        except ValueError:
            pass
        print("invalid number. try again.")
def yes(prompt):
    while True:
        answer = input(prompt + " (y/n): ").lower().strip()
        if answer == "y" or answer == "n":
            return answer == "y"
        print("input y or n.")
def money(label, amount):
    print(f"{label}: ${amount:.2f}")
def calculate(a, z, b, x):
    return (a) * z + (b) * x
def main():
    count = 0
    total = 0
    while yes("Process another?"):
        name = input("Name: ")
        clas= input("Class: ")
        a = number("Economy-(23kg)/ Business-(32kg)/ First Class-(40kg)/  kg: ")
        b = number("number of additional bag:")
        z = number("Within allowance-($0)/ Excess weight-($15/kg)/ charge: ")
        x = number("Additional bag-($50/bag)/ baggage>50kg-(rejected)/ charge: ")
        result = calculate(a, z, b, x)
        money("result", result)
        count += 1
        total += result
    print("count:", count)
    money("total", total)
main()