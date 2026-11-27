package controlador;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

import modelo.AceptacionRechazo;
import modelo.AceptacionRechazo.Resultado;
import modelo.Distribucion;
import vista.Consola;
import vista.ReporteCsv;

public class PracticaController {

    public void ejecutar(int[] tamanos, long semilla, Path directorio) throws IOException {
        List<Resultado> resultados = new ArrayList<>();
        for (Distribucion distribucion : Distribucion.DISTRIBUCIONES) {
            for (int n : tamanos) {
                resultados.add(AceptacionRechazo.ejecutar(distribucion, n, semilla));
            }
        }

        int mayor = tamanos[tamanos.length - 1];
        Resultado principal = AceptacionRechazo.ejecutar(Distribucion.PRINCIPAL, mayor, semilla);

        Consola.mostrarEncabezado(tamanos, semilla);
        Consola.mostrarCandidatos(principal);
        Consola.mostrarTabla(resultados);

        ReporteCsv.exportar(principal, resultados, directorio);
        Consola.mostrarArchivos(directorio);
    }
}
