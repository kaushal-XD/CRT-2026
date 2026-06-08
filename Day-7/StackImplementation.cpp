#include <iostream>
using namespace std;

class stack {
private:
    int size;
    int top;
    int *arr;

public:
    stack(int a) {
        size = a;
        arr = new int[size];
        top = -1;
    }

    bool isFull() {
        return (top == size - 1);
    }

    bool isEmpty() {
        return (top == -1);
    }

    void push(int val) {
        if (isFull()) {
            cout << "\nStack is full." << endl;
            return;
        }
        arr[++top] = val;
    }

    void pop() {
        if (isEmpty()) {
            cout << "\nStack is empty." << endl;
            return;
        }
        cout << "[ " << arr[top--] << " ]" << endl;
    }

    void peek() {
        if (isEmpty()) {
            cout << "\nStack is empty." << endl;
            return;
        }
        cout << "[ " << arr[top] << " ]" << endl;
    }

    void display() {
        if (isEmpty()) {
            cout << "\nStack is empty." << endl;
            return;
        }
        for (int i = top; i >= 0; i--) {
            cout << "[ " << arr[i] << " ]" << endl;
        }
    }

    ~stack() {
        delete[] arr;
    }
};

int main() {
    int s;
    cout << "Enter stack size: ";
    cin >> s;
    stack st(s);
    int choice;

    while (true) {
        cout << "\n1. Push\n2. Pop\n3. Display\n4. Peek\n5. Exit\nChoice: ";
        cin >> choice;

        if (choice == 1) {
            int val;
            cout << "Enter element: ";
            cin >> val;
            st.push(val);
        } else if (choice == 2) {
            st.pop();
        } else if (choice == 3) {
            st.display();
        } else if (choice == 4) {
            st.peek();
        } else {
            break;
        }
    }
    return 0;
}