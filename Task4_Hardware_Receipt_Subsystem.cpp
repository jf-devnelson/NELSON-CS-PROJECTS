// TVET CDACC Computer Science Level 6
// Understand Algorithms and Data Structures - Task 4
// Hardware receipt subsystem using arrays.

#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

int main() {
    const int SIZE = 5;

    int Itemcode[SIZE] = {110, 120, 130, 140, 150};
    string Particulars[SIZE] = {"Panga", "Jembe", "Slasher", "Hammer", "Pliers"};
    double Itemprice[SIZE] = {350, 250, 200, 450, 210};
    int Itemquantity[SIZE] = {12, 10, 11, 12, 34};
    double Itemcost[SIZE];

    double totalAmount = 0.0;
    int totalQuantity = 0;

    // Calculate the cost of each item and the receipt totals.
    for (int i = 0; i < SIZE; ++i) {
        Itemcost[i] = Itemprice[i] * Itemquantity[i];
        totalAmount += Itemcost[i];
        totalQuantity += Itemquantity[i];
    }

    cout << "                 NURU HARDWARE LTD\n";
    cout << left << setw(10) << "Code"
         << setw(18) << "Particulars"
         << right << setw(12) << "Price"
         << setw(12) << "Quantity"
         << setw(12) << "Cost" << "\n";
    cout << string(64, '-') << "\n";

    cout << fixed << setprecision(2);
    for (int i = 0; i < SIZE; ++i) {
        cout << left << setw(10) << Itemcode[i]
             << setw(18) << Particulars[i]
             << right << setw(12) << Itemprice[i]
             << setw(12) << Itemquantity[i]
             << setw(12) << Itemcost[i] << "\n";
    }

    cout << string(64, '-') << "\n";
    cout << left << setw(40) << "TOTAL"
         << right << setw(12) << totalAmount << "\n";
    cout << "ITEMS: " << SIZE << "\n";
    cout << "TOTAL QUANTITY: " << totalQuantity << "\n";

    return 0;
}
