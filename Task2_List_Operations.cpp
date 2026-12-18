// TVET CDACC Computer Science Level 6
// Understand Algorithms and Data Structures - Task 2
// List operations using the C++ Standard Library.

#include <iostream>
#include <list>
#include <string>
#include <algorithm>
using namespace std;

int main() {
    list<string> days = {"Tuesday", "Wednesday", "Friday", "Sunday"};

    cout << "Initial list: ";
    for (const string& day : days) cout << day << " ";
    cout << "\n";

    // Insert Monday immediately before Tuesday.
    auto position = find(days.begin(), days.end(), "Tuesday");
    if (position != days.end()) days.insert(position, "Monday");

    cout << "After inserting Monday: ";
    for (const string& day : days) cout << day << " ";
    cout << "\n";

    // Insert Saturday, then remove it.
    days.push_back("Saturday");
    cout << "After inserting Saturday: ";
    for (const string& day : days) cout << day << " ";
    cout << "\n";

    days.remove("Saturday");
    cout << "After deleting Saturday: ";
    for (const string& day : days) cout << day << " ";
    cout << "\n";

    if (!days.empty()) {
        cout << "First element: " << days.front() << "\n";
        cout << "Last element: " << days.back() << "\n";
    }

    cout << "List in reverse order: ";
    for (auto it = days.rbegin(); it != days.rend(); ++it)
        cout << *it << " ";
    cout << "\n";

    return 0;
}
