package vista;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

import modelo.Estadisticas;

public final class ReporteCsv {

    private ReporteCsv() {
    }

    public static void exportar(double[] uniformes, double[] exponenciales,
                                List<Estadisticas> tabla, Path directorio) throws IOException {
        Files.createDirectories(directorio);
        exportarMuestra(uniformes, exponenciales, directorio.resolve("muestra_java.csv"));
        exportarEstadisticas(tabla, directorio.resolve("estadisticas_java.csv"));
    }

    private static void exportarMuestra(double[] uniformes, double[] exponenciales, Path ruta)
            throws IOException {
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            escritor.write("n,u,x");
            escritor.newLine();
            for (int indice = 0; indice < uniformes.length; indice++) {
                escritor.write((indice + 1) + "," + uniformes[indice] + "," + exponenciales[indice]);
                escritor.newLine();
            }
        }
    }

    private static void exportarEstadisticas(List<Estadisticas> tabla, Path ruta) throws IOException {
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            escritor.write("lambda,media_teorica,media,error_media,varianza_teorica,varianza,error_varianza");
            escritor.newLine();
            for (Estadisticas e : tabla) {
                escritor.write(e.lambda + "," + e.mediaTeorica + "," + e.mediaExperimental + ","
                        + e.errorMedia + "," + e.varianzaTeorica + "," + e.varianzaExperimental + ","
                        + e.errorVarianza);
                escritor.newLine();
            }
        }
    }
}
