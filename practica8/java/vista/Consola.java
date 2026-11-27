package vista;

import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

import modelo.Estadisticas;

public final class Consola {

    private Consola() {
    }

    private static void titulo(String texto) {
        System.out.println("-".repeat(78));
        System.out.println(texto);
        System.out.println("-".repeat(78));
    }

    public static void mostrarEncabezado(int cantidad, double lambda) {
        System.out.println("=".repeat(78));
        System.out.println("PRACTICA 8 - TRANSFORMADA INVERSA (JAVA)");
        System.out.println("=".repeat(78));
        System.out.println("X = -ln(1 - U) / lambda        U ~ U(0,1)");
        System.out.printf(Locale.US, "Cantidad de valores = %d%n", cantidad);
        System.out.printf(Locale.US, "Lambda principal    = %s%n", lambda);
        System.out.println();
    }

    private static void tablaMedidas(Estadisticas e) {
        System.out.printf(Locale.US, "%-10s %14s %12s %10s%n", "Medida", "Experimental", "Teorica", "Error %");
        System.out.printf(Locale.US, "%-10s %14.6f %12.6f %9.4f%%%n",
                "Media", e.mediaExperimental, e.mediaTeorica, e.errorMedia);
        System.out.printf(Locale.US, "%-10s %14.6f %12.6f %9.4f%%%n",
                "Varianza", e.varianzaExperimental, e.varianzaTeorica, e.errorVarianza);
        System.out.println();
    }

    public static void mostrarUniformes(Estadisticas uniforme) {
        titulo("1. GENERACION DE VARIABLES UNIFORMES U(0,1)");
        tablaMedidas(uniforme);
    }

    public static void mostrarTransformada(double[] uniformes, double[] exponenciales, double lambda) {
        titulo("2. TRANSFORMADA INVERSA (lambda = " + lambda + ")");
        System.out.printf(Locale.US, "%3s  %12s  %20s%n", "n", "U", "X = -ln(1-U)/lambda");
        int limite = Math.min(10, uniformes.length);
        for (int indice = 0; indice < limite; indice++) {
            System.out.printf(Locale.US, "%3d  %12.8f  %20.8f%n",
                    indice + 1, uniformes[indice], exponenciales[indice]);
        }
        System.out.printf(Locale.US, "Cantidad de datos generados: %d%n", exponenciales.length);
        System.out.println();
    }

    public static void mostrarEstadisticas(Estadisticas principal) {
        titulo("4. COMPARACION DE MEDIDAS ESTADISTICAS (lambda = " + principal.lambda + ")");
        tablaMedidas(principal);
    }

    public static void mostrarTablaLambdas(List<Estadisticas> tabla) {
        titulo("5. EXPERIMENTACION CON DIFERENTES VALORES DE LAMBDA");
        System.out.printf(Locale.US, "%6s  %10s  %10s  %7s  %9s  %9s  %7s%n",
                "lambda", "Media teo", "Media exp", "Err %", "Var teo", "Var exp", "Err %");
        for (Estadisticas e : tabla) {
            System.out.printf(Locale.US, "%6.2f  %10.4f  %10.4f  %7.3f  %9.4f  %9.4f  %7.3f%n",
                    e.lambda, e.mediaTeorica, e.mediaExperimental, e.errorMedia,
                    e.varianzaTeorica, e.varianzaExperimental, e.errorVarianza);
        }
        System.out.println();
    }

    public static void mostrarArchivos(Path directorio) {
        System.out.println("CSV generados en: " + directorio.toAbsolutePath());
    }
}
