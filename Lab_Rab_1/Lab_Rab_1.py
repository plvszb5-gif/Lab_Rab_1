import random

def generate_random(count, min_value, max_value):
    return [random.randint(min_value, max_value) for _ in range(count)]

def main():
    max_value = 9 * 100
    element_count = 9 + 10
    
    random_list = generate_random(element_count, 5, max_value)
    print(random_list)

if __name__ == "__main__":
    main()