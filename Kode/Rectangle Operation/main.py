from calculations import calculate_area

def main(): 
    rectangles = [
        (5, 3),
        (10, 4),
        (6, 2)
    ]

    for length, width in rectangles: 
        print(f'Luas persegi panjang dengan panjang: {length} dan lebar : {width} adalah {calculate_area(length, width)}')


if __name__ == "__main__":
    main()