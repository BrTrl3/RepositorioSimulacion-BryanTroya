package vista;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

import modelo.AceptacionRechazo.Resultado;

public final class ReporteCsv {

    private ReporteCsv() {
    }

    public static void exportar(Resultado principal, List<Resultado> resultados, Path directorio)
            throws IOException {
        Files.createDirectories(directorio);
        exportarCandidatos(principal, directorio.resolve("candidatos_java.csv"));
        exportarResumen(resultados, directorio.resolve("resumen_java.csv"));
    }

    private static void exportarCandidatos(Resultado resultado, Path ruta) throws IOException {
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            escritor.write("i,x,u,aceptado");
            escritor.newLine();
            for (int i = 0; i < resultado.getGenerados(); i++) {
                escritor.write((i + 1) + "," + resultado.candidatos[i] + "," + resultado.uniformes[i]
                        + "," + (resultado.aceptado[i] ? 1 : 0));
                escritor.newLine();
            }
        }
    }

    private static void exportarResumen(List<Resultado> resultados, Path ruta) throws IOException {
        try (BufferedWriter escritor = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            escritor.write("distribucion,n,aceptados,rechazados,eficiencia,eficiencia_teorica");
            escritor.newLine();
            for (Resultado r : resultados) {
                escritor.write(r.distribucion.getNombre() + "," + r.getGenerados() + ","
                        + r.aceptados + "," + r.getRechazados() + "," + r.getEficiencia() + ","
                        + r.distribucion.getEficienciaTeorica());
                escritor.newLine();
            }
        }
    }
}
