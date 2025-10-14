import os
from collections import deque

TIME_SLICE = 5

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("\033[1;36m" + "🚆 Round Robin Ticket Service Desk".center(60) + "\033[0m")
    print("="*60)

def print_queue(queue):
    print("\033[1;34mQueue:\033[0m")
    if queue:
        for c in queue:
            print(f"  \033[1;32m●\033[0m {c['name']} \033[0;37m({c['tickets']} ticket{'s' if c['tickets']>1 else ''})\033[0m")
    else:
        print("  \033[2mNo customers in queue.\033[0m")
    print("-"*60)

def add_customer(queue):
    name = input("Enter customer name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        tickets = int(input("Tickets needed: "))
        if tickets < 1:
            print("Tickets must be at least 1.")
            return
    except ValueError:
        print("Invalid number.")
        return
    queue.append({'name': name, 'tickets': tickets})
    print(f"\033[1;32mAdded {name} with {tickets} ticket(s).\033[0m")

def serve_customers(queue):
    log = []
    q = deque(queue)
    while q:
        customer = q.popleft()
        name, tickets = customer['name'], customer['tickets']
        serve = min(TIME_SLICE, tickets)
        tickets -= serve
        log.append(f"✅ Serving {name} → {serve} ticket(s)")
        if tickets > 0:
            log.append(f"↩ {name} still needs {tickets} ticket(s), rejoining queue")
            q.append({'name': name, 'tickets': tickets})
        else:
            log.append(f"🎉 {name} is fully served!")
    log.append("✔ All customers served. Desk Closed.")
    return log

def main():
    queue = []
    while True:
        clear_screen()
        print_header()
        print_queue(queue)
        print("Options:")
        print("  1. Add customer")
        print("  2. Start serving")
        print("  3. Reset queue")
        print("  4. Exit")
        choice = input("\nChoose an option (1-4): ").strip()
        if choice == '1':
            add_customer(queue)
            input("\nPress Enter to continue...")
        elif choice == '2':
            if not queue:
                print("\033[1;31mQueue is empty!\033[0m")
                input("Press Enter to continue...")
                continue
            log = serve_customers(queue)
            queue.clear()
            clear_screen()
            print_header()
            print("\033[1;35mServing Output:\033[0m\n")
            for line in log:
                print(line)
            input("\nPress Enter to return to main menu...")
        elif choice == '3':
            queue.clear()
            print("\033[1;31mQueue reset.\033[0m")
            input("Press Enter to continue...")
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()