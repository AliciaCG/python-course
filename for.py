mylist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in mylist:
    print(num)

for num in mylist:
    print("hello")

for num in mylist:
    if num % 2 == 0:
        print(f"the numbert {num} is even")
    else:
        print(f"the number {num} is odd")

list_sum = 0

for num in mylist:
    list_sum = list_sum + num

    print(list_sum)

my_string = "Hello Alicia, I hope you have a great day"

for letter in my_string:
    print(letter)
