// Clase principal del archivo
public class CuentaBancaria {

    // Atributos (variables de la clase)
    private String titular;
    private double saldo;

    // Constructor
    public CuentaBancaria(String titular, double saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial;
    }

    // Método para ingresar dinero
    public void ingresar(double cantidad) {
        if (cantidad > 0) {
            saldo += cantidad;
            System.out.println("Ingreso realizado correctamente.");
        } else {
            System.out.println("La cantidad debe ser positiva.");
        }
    }

    // Método para retirar dinero
    public void retirar(double cantidad) {
        if (cantidad > 0 && cantidad <= saldo) {
            saldo -= cantidad;
            System.out.println("Retirada realizada correctamente.");
        } else {
            System.out.println("No hay saldo suficiente o cantidad inválida.");
        }
    }

    // Método para mostrar información
    public void mostrarDatos() {
        System.out.println("Titular: " + titular);
        System.out.println("Saldo actual: " + saldo + "€");
    }

    // Método main (punto de entrada del programa)
    public static void main(String[] args) {

        // Crear objeto
        CuentaBancaria cuenta1 = new CuentaBancaria("Pablo", 1000);

        // Usar métodos
        cuenta1.mostrarDatos();
        cuenta1.ingresar(500);
        cuenta1.mostrarDatos();
        cuenta1.retirar(300);
        cuenta1.mostrarDatos();
    }
}