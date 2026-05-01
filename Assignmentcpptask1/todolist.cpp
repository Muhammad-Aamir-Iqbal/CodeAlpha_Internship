#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <sstream>
#include <limits>
#include <cctype>

using namespace std;

class todolist {
    int t_id;
    string t_name;
    string t_description;
    char status;

public:
    void setter(int id, string name, string des, char s) {
        t_id = id;
        t_name = name;
        t_description = des;
        status = s;
    }

    int getId() { return t_id; }
    string getName() { return t_name; }
    string getDesc() { return t_description; }
    char getStatus() { return status; }

    void display() {
        cout << "ID: " << t_id
             << " | Name: " << t_name
             << " | Desc: " << t_description
             << " | Status: " << status << endl;
    }
};

int getNextID() {
    ifstream file("todolist.txt");
    string line;
    int id = 0;
    while (getline(file, line)) {
        id++;
    }
    file.close();
    return id + 1;
}

void addTask() {
    todolist todo;
    string name, desc;
    char s;

    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    cout << "Enter Task Name: ";
    getline(cin, name);

    cout << "Enter Description: ";
    getline(cin, desc);

    cout << "Enter Status (P = Pending / C = Completed): ";
    cin >> s;
    s = toupper(s);

    if (s != 'P' && s != 'C') {
        cout << "Invalid status. Setting to Pending (P).\n";
        s = 'P';
    }

    int id = getNextID();
    todo.setter(id, name, desc, s);

    ofstream file("todolist.txt", ios::app);
    file << todo.getId() << "|"
         << todo.getName() << "|"
         << todo.getDesc() << "|"
         << todo.getStatus() << endl;
    file.close();

    cout << "Task added successfully!\n";
}

void viewTasks() {
    ifstream file("todolist.txt");
    string line;

    cout << "\n--- TASK LIST ---\n";

    while (getline(file, line)) {
        stringstream ss(line);
        string id, name, desc, status;

        getline(ss, id, '|');
        getline(ss, name, '|');
        getline(ss, desc, '|');
        getline(ss, status, '|');

        cout << "ID: " << id
             << " | Name: " << name
             << " | Desc: " << desc
             << " | Status: " << status << endl;
    }

    file.close();
}

void markCompleted() {
    vector<string> tasks;
    ifstream file("todolist.txt");
    string line;

    while (getline(file, line)) {
        tasks.push_back(line);
    }
    file.close();

    int id;
    cout << "Enter Task ID to mark completed: ";
    cin >> id;

    bool found = false;
    for (int i = 0; i < tasks.size(); i++) {
        stringstream ss(tasks[i]);
        string tempId;
        getline(ss, tempId, '|');

        if (tempId == to_string(id)) {
            tasks[i].back() = 'C';
            found = true;
        }
    }

    if (!found) {
        cout << "Task ID not found.\n";
        return;
    }

    ofstream out("todolist.txt");
    for (string t : tasks) {
        out << t << endl;
    }
    out.close();

    cout << "Task Marked Completed!\n";
}

int main() {
    int choice;

    while (true) {
        cout << "\n===== TO-DO LIST MENU =====\n";
        cout << "1. Add Task\n";
        cout << "2. View Tasks\n";
        cout << "3. Mark Task Completed\n";
        cout << "4. Exit\n";
        cout << "Enter choice: ";
        cin >> choice;

        switch (choice) {
        case 1:
            addTask();
            break;
        case 2:
            viewTasks();
            break;
        case 3:
            markCompleted();
            break;
        case 4:
            cout << "Exiting...\n";
            return 0;
        default:
            cout << "Invalid choice!\n";
        }
    }
}