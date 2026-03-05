st = "Print only the words that start with s in this sentence"

for words in st.split():
    if words[0].lower() == "s" and len(words) > 1:
        print(words)
    else:
        continue


mylist = list(range(11))
for num in mylist:
    if num % 2:
        continue
    else:
        print(num)
print(mylist)

# or you could do

for num in range(0, 11, 2):
    print(num)


mylist2 = [x for x in range(1, 51) if x % 3 == 0]
print(mylist2)


st = "Print every word in this sentence that has an even number of letters"
for word in st.split():
    if len(word) % 2 == 0:
        print(word + "- even")
    else:
        continue


# fizzbuzz

for num in range(1, 101):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")

    else:
        print(num)
