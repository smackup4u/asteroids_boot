def main():
    print("Bitte geben sie die Nummer ein: ")
    number_str = input()
    text_str = "1234567"
    length_str = 0
    for i in number_str:
        length_str += 1
    
    print(f"Der Text hat {length_str} character.")
    print(f"Build in Python length {len(number_str)}")
    return

if __name__ == "__main__":
    main()
