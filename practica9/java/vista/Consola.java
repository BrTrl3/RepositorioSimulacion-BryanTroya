package vista;

import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

import modelo.AceptacionRechazo.Resultado;
import modelo.Distribucion;

public final class Consola {

    private Consola() {
    }

    private static void titulo(String texto) {
        System.out.println("-".repeat(78));
        System.out.println(texto);
        System.out.println("-".repeat(78));
    }

    public static void mostrarEncabezado(int[] tamanos, long semilla) {
        System.out.println("=".repeat(78));
        System.out.println("PRACTICA 9 - ACEPTACION-RECHAZO DE VON NEUMANN (JAVA)");
        System.out.println("=".repeat(78));
        System.out.println("Propuesta g(x) = 1 en [0,1]      Aceptar X si U <= f(X) / (M g(X))");
        for (Distribucion d : Distribucion.DISTRIBUCIONES) {
            System.out.printf(Locale.US, "  %-12s  M = %.0f   eficiencia teorica = %.2f %%%n",
                    d.getNombre(), d.getM(), d.getEficienciaTeorica());
        }
        System.out.printf(Locale.US, "Semilla del LCG = %d%n", semilla);
        System.out.println();
    }

    public static void mostrarCandidatos(Resultado resultado) {
        Distribucion d = resultado.distribucion;
        titulo("PRIMEROS 10 CANDIDATOS (" + d.getNombre() + ", N = " + resultado.getGenerados() + ")");
        System.out.printf(Locale.US, "%3s  %10s  %10s  %11s  %s%n", "i", "X", "U", "R = f/(Mg)", "Decision");
        int limite = Math.min(10, resultado.getGenerados());
        for (int i = 0; i < limite; i++) {
            double x = resultado.candidatos[i];
            System.out.printf(Locale.US, "%3d  %10.6f  %10.6f  %11.6f  %s%n",
                    i + 1, x, resultado.uniformes[i], d.f(x) / d.getM(),
                    resultado.aceptado[i] ? "aceptado" : "rechazado");
        }
        System.out.println();
    }

    public static void mostrarTabla(List<Resultado> resultados) {
        titulo("RESULTADOS DE LAS SIMULACIONES");
        System.out.printf(Locale.US, "%-12s  %10s  %9s  %10s  %10s  %9s%n",
                "Distribucion", "Candidatos", "Aceptados", "Rechazados", "Eficiencia", "Teorica");
        for (Resultado r : resultados) {
            System.out.printf(Locale.US, "%-12s  %10d  %9d  %10d  %9.2f%%  %8.2f%%%n",
                    r.distribucion.getNombre(), r.getGenerados(), r.aceptados, r.getRechazados(),
                    r.getEficiencia(), r.distribucion.getEficienciaTeorica());
        }
        System.out.println();
    }

    public static void mostrarArchivos(Path directorio) {
        System.out.println("CSV generados en: " + directorio.toAbsolutePath());
    }
}
