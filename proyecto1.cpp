#include <iostream>
#include <string>
using namespace std;

int main() {
    string nombre;
    int edad;
    string correo;

    cout << "Fieledef_form" << endl;

    cout << "Nombre: ";
    getline(cin, nombre); 

    cout << "Edad: ";
    cin >> edad;
    cin.ignore(); 

    cout << "Correo: ";
    getline(cin, correo);

    cout << "\n---Registrado :D----" << endl;
    cout << "Nombre: " << nombre << endl;
    cout << "Edad: " << edad << endl;
    cout << "Correo: " << correo << endl;

    return 0;
}
