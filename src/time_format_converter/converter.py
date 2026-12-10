import re



def main():
    print(convert(input("Hours: ")))


def convert(s):
    try: 
        match = re.fullmatch(r'(\d{1,2})(?::(\d{1,2}))? (AM|PM) to (\d{1,2})(?::(\d{1,2}))? (AM|PM)', s.strip())

        if not match:
            raise ValueError("Invalid format")

        h1,m1,t1,h2,m2,t2 = match.groups()

        if not(1 <= int(h1) <= 12) or not(1 <= int(h2) <= 12):
            raise ValueError("Invalid format")
        if m1 is not None and not(len(m1) == 2 and 0 <= int(m1) <= 59) :
            raise ValueError("Invalid format")
        if m2 is not None and not(len(m2) == 2 and 0 <= int(m2) <= 59):
            raise ValueError("Invalid format")

        return f"{criteria(h1, m1,t1)} to {criteria(h2, m2,t2)}"

        

    except EOFError: 
        print("You must give input")
        pass

def criteria(hour, minutes,format):
    hour = int(hour)
    minutes = int(minutes) if minutes else 0

    if format == 'AM':
        if hour == 12:
             hour = 0
    elif format == 'PM':
         if hour != 12:
              hour += 12
         else:
            hour = 12
    return f"{hour:02}:{minutes:02}"



if __name__ == "__main__":
    main()



