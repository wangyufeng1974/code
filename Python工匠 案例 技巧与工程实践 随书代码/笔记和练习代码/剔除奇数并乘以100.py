def remove_odd_mul_100(numbers):
    results=[]
    for number in numbers:
        if number%2==1:
            continue
        results.append(number*100)
    return results


if __name__ == '__main__':
    numbers=[1,2,3,4,5,6]
    print(remove_odd_mul_100(numbers))
