## Multi thtreading with thread pool executor
 
from concurrent.futures import ThreadPoolExecutor
import time

def print_number(number):
    time.sleep(1)
    return f"Number:{number}"

numbers=[1,2,3,4,5,6,7,8,9,0]
## Max_workers=3 means 3 threads
with ThreadPoolExecutor(max_workers=3) as executor:
    results=executor.map(print_number,numbers)

t=time.time()
for result in results:
    print(result)

finished_time=time.time()-t
print(finished_time)

## Even though we give sleep time of 1 second for every execution but with help of ThreadPoolExecutor it executes in 0.0006 seconds