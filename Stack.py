class Stack:
    def __init__(self, capacity):
        self._capacity = capacity
        self._items = []

    def is_full(self):
        return len(self._items) == self._capacity

    def is_empty(self):
        return len(self._items) == 0

    def push_stack(self, element):
        if self.is_full():
            print('Stack Full. Cannot insert anymore.')
        else:
            self._items.append(element)
            print(f'{element} pushed onto stack.')

    def pop_stack(self):
        if self.is_empty():
            print('Stack Empty. Cannot pop anymore.')
        else:
            element = self._items.pop()
            print(f'{element} popped from stack.')

    def peek_stack(self):
        if self.is_empty():
            print('Stack Empty!')
        else:
            print(f'{self._items[-1]} is on top of the stack.')

    def size_of_stack(self):
        print(f'Stack size: {len(self._items)}')

    def display_stack(self):
        if self.is_empty():
            print('Stack Empty!')
        else:
            print('Elements in stack are:')
            for item in self._items:
                print(item)
            print('End')


if __name__ == "__main__":
    try:
        capacity = int(input('Enter Stack capacity: '))
        my_stack = Stack(capacity)

        while True:
            print('\n1: Push\n2: Pop\n3: Peek\n4: Size\n5: Display\n6: Exit')
            try:
                op = int(input('Enter your choice: '))
            except ValueError:
                print('Invalid input. Please enter a number.')
                continue

            if op == 1:
                try:
                    element = int(input('Enter the element: '))
                    my_stack.push_stack(element)
                except ValueError:
                    print('Invalid element. Please enter an integer.')
            elif op == 2:
                my_stack.pop_stack()
            elif op == 3:
                my_stack.peek_stack()
            elif op == 4:
                my_stack.size_of_stack()
            elif op == 5:
                my_stack.display_stack()
            elif op == 6:
                print('Thank You....')
                break
            else:
                print('Invalid Choice.....')
    except ValueError:
        print('Invalid capacity. Please enter an integer.')
