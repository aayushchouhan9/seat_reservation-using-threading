import time as t
import threading as T

avail_seat = 5
lock = T.Lock()

def reserve_seat(person_name):
    global avail_seat

    lock.acquire()

    print("\nLOADING... Your seat allotment is in progress...\n")
    t.sleep(1)

    print(f"{person_name} is trying to reserve a seat...")
    t.sleep(1)

    if avail_seat > 0:
        avail_seat -= 1
        print(f"{person_name} successfully reserved a seat!")
        print(f"Seats remaining: {avail_seat}\n")
    else:
        print(f"{person_name} could NOT reserve a seat — No seats left!\n")

    lock.release()


def cancel_seat(person_name):
    global avail_seat

    lock.acquire()
    print(f"\n{person_name} requested to cancel their seat...")
    t.sleep(1)

    avail_seat += 1
    print(f"{person_name} canceled their seat.")
    print(f"Seats available now: {avail_seat}\n")

    lock.release()




num_people = int(input("Enter number of people trying to reserve seats: "))

threads = []
people = []  

for i in range(num_people):
    name = input(f"Enter name of person {i+1}: ")
    people.append(name)

    t1 = T.Thread(target=reserve_seat, args=(name,))
    threads.append(t1)
    t1.start()

for t1 in threads:
    t1.join()




cancel_count = int(input("\nhow many people want to cancel seat? "))

cancel_threads = []

for i in range(cancel_count):
    cname = input(f"Enter name of person canceling seat {i+1}: ")

    t2 = T.Thread(target=cancel_seat, args=(cname,))
    cancel_threads.append(t2)
    t2.start()

for t2 in cancel_threads:
    t2.join()

print("\nall reservations and cancellations are completed successfully.\n")
