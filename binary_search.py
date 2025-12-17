
import random
import string
import time

# domain tld
tld = [".com", ".net", ".org", ".edu"]

# Define the possible characters for the string
characters = string.ascii_letters# + string.digits + string.punctuation

def create_random_domain_dict(num_pairs)->list:    
    random_list = []
    while len(random_list) < num_pairs:
        random_list.append(''.join(random.choices(characters, k=random.randint(10, 50)))+tld[random.randint(0, len(tld)-1)])
    
    random_list.sort()
    return random_list

def binary_search(arr, target):
    
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        
        mid = low + (high - low) // 2  # Calculate the middle index
        
        # Check if the target is present at the middle
        if arr[mid] == target:
            return mid
        
        # If target is greater, ignore the left half
        elif arr[mid] < target:
            low = mid + 1

        # If target is smaller, ignore the right half
        else:
            high = mid - 1

    return -1  # Target not found

try:
    
    
    domains = create_random_domain_dict(random.randint(0 , 10000))
    print('Number of domains: ', len(domains));
    start_time = time.perf_counter()
    
    target = domains[random.randint(0, len(domains)-1)]
    target_index = binary_search(domains, target)
    print(target_index, target)

    end_time = time.perf_counter()
    print(f"Binary Search Execution Time: {end_time - start_time:.4f} seconds")

except Exception as ex:
    print(ex) 