from operations import calculate_area

def main():
    rectangle =[
        (3, 5),
        (10, 4),
        (6, 2)
    ]

    for length, width in rectangle:
        print(f"panjang {length} dan lebar {width} : {calculate_area(length, width)}")

if __name__ == "__main__":
    main()