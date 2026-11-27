package controlador;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;

import modelo.Estadisticas;
import modelo.LCG;
import modelo.TransformadaInversa;
import vista.Consola;
import vista.ReporteCsv;

public class PracticaController {

    public void ejecutar(int cantidad, double lambda, Path directorio) throws IOException {
        TransformadaInversa.validarLambda(lambda);

        // 1. Generacion de variables uniformes
        double[] uniformes = new LCG().generarUniformes(cantidad);
        Estadisticas uniforme = Estadisticas.uniforme(uniformes);

        // 2. Transformada inversa con el lambda principal
        double[] exponenciales = TransformadaInversa.exponenciales(uniformes, lambda);
        Estadisticas principal = Estadisticas.exponencial(exponenciales, lambda);

        // 5. Experimentacion con diferentes valores de lambda (mismos U)
        TreeSet<Double> tasas = new TreeSet<>();
        for (double tasa : TransformadaInversa.TASAS) {
            tasas.add(tasa);
        }
        tasas.add(lambda);
        List<Estadisticas> tabla = new ArrayList<>();
        for (double tasa : tasas) {
            tabla.add(Estadisticas.exponencial(TransformadaInversa.exponenciales(uniformes, tasa), tasa));
        }

        Consola.mostrarEncabezado(cantidad, lambda);
        Consola.mostrarUniformes(uniforme);
        Consola.mostrarTransformada(uniformes, exponenciales, lambda);
        Consola.mostrarEstadisticas(principal);
        Consola.mostrarTablaLambdas(tabla);

        ReporteCsv.exportar(uniformes, exponenciales, tabla, directorio);
        Consola.mostrarArchivos(directorio);
    }
}
