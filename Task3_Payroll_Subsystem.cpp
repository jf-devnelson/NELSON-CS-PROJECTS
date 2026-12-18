// TVET CDACC Computer Science Level 6
// Understand Algorithms and Data Structures - Task 3
// Payroll subsystem using parallel arrays and a while loop.

#include <iostream>
#include <iomanip>
#include <string>
#include <utility>
using namespace std;

int main() {
    const double TAX_RATE = 0.05;
    int numberOfEmployees;

    cout << "Enter the number of employees: ";
    cin >> numberOfEmployees;

    while (numberOfEmployees <= 0) {
        cout << "Please enter a number greater than zero: ";
        cin >> numberOfEmployees;
    }

    // Parallel dynamic arrays store each employee's details.
    int* employeeNumber = new int[numberOfEmployees];
    string* employeeName = new string[numberOfEmployees];
    string* gender = new string[numberOfEmployees];
    string* department = new string[numberOfEmployees];
    double* salary = new double[numberOfEmployees];
    double* tax = new double[numberOfEmployees];
    double* netPay = new double[numberOfEmployees];

    int i = 0;
    while (i < numberOfEmployees) {
        cout << "\nEmployee " << i + 1 << "\n";
        cout << "Employee number: ";
        cin >> employeeNumber[i];

        cout << "Name: ";
        getline(cin >> ws, employeeName[i]);

        cout << "Gender (M/F): ";
        getline(cin >> ws, gender[i]);

        cout << "Department: ";
        getline(cin >> ws, department[i]);

        cout << "Salary: ";
        cin >> salary[i];

        tax[i] = salary[i] * TAX_RATE;
        netPay[i] = salary[i] - tax[i];
        ++i;
    }

    // Sort complete employee records by net pay, highest to lowest.
    for (int a = 0; a < numberOfEmployees - 1; ++a) {
        for (int b = a + 1; b < numberOfEmployees; ++b) {
            if (netPay[b] > netPay[a]) {
                swap(employeeNumber[a], employeeNumber[b]);
                swap(employeeName[a], employeeName[b]);
                swap(gender[a], gender[b]);
                swap(department[a], department[b]);
                swap(salary[a], salary[b]);
                swap(tax[a], tax[b]);
                swap(netPay[a], netPay[b]);
            }
        }
    }

    double totalSalary = 0.0;
    double totalTax = 0.0;
    double totalNetPay = 0.0;

    cout << "\nPAYROLL FOR THE MONTH OF DECEMBER 2026\n";
    cout << left << setw(18) << "Employee Number"
         << setw(20) << "Name"
         << setw(10) << "Gender"
         << setw(18) << "Department"
         << right << setw(12) << "Salary"
         << setw(15) << "Tax deducted"
         << setw(12) << "Net Pay" << "\n";
    cout << string(105, '-') << "\n";

    cout << fixed << setprecision(2);
    for (int j = 0; j < numberOfEmployees; ++j) {
        cout << left << setw(18) << employeeNumber[j]
             << setw(20) << employeeName[j]
             << setw(10) << gender[j]
             << setw(18) << department[j]
             << right << setw(12) << salary[j]
             << setw(15) << tax[j]
             << setw(12) << netPay[j] << "\n";

        totalSalary += salary[j];
        totalTax += tax[j];
        totalNetPay += netPay[j];
    }

    cout << string(105, '-') << "\n";
    cout << left << setw(66) << "TOTAL"
         << right << setw(12) << totalSalary
         << setw(15) << totalTax
         << setw(12) << totalNetPay << "\n";

    delete[] employeeNumber;
    delete[] employeeName;
    delete[] gender;
    delete[] department;
    delete[] salary;
    delete[] tax;
    delete[] netPay;

    return 0;
}
