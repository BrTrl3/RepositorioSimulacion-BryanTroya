import java.io.IOException;
import java.nio.file.Paths;
import java.util.Arrays;

import controlador.PracticaController;
import modelo.LCG;

public final class Main {

    private Main() {
    }

    public static void main(String[] args) {
        int[] tamanos = {1000, 5000, 10000};
        long semilla = LCG.SEMILLA;
        String salida = "resultados/java";

        try {
            for (int indice = 0; indice < args.length; indice++) {
                String argumento = args[indice];
                switch (argumento) {
                    case "--sizes":
                        tamanos = Arrays.stream(valorRequerido(args, ++indice, argumento).split(","))
                                .mapToInt(texto -> Integer.parseInt(texto.trim()))
                                .sorted()
                                .distinct()
                                .toArray();
                        break;
                    case "--seed":
                        semilla = Long.parseLong(valorRequerido(args, ++indice, argumento));
                        break;
                    case "--output-dir":
                        salida = valorRequerido(args, ++indice, argumento);
                        break;
                    case "--help":
                    case "-h":
                        mostrarAyuda();
                        return;
                    default:
                        throw new IllegalArgumentException("argumento no reconocido: " + argumento);
                }
            }
            if (tamanos.length == 0) {
                throw new IllegalArgumentException("debe indicar al menos un tamano");
            }
        } catch (IllegalArgumentException error) {
            System.err.println("Error: " + error.getMessage());
            mostrarAyuda();
            System.exit(2);
            return;
        }

        try {
            new PracticaController().ejecutar(tamanos, semilla, Paths.get(salida));
        } catch (IllegalArgumentException error) {
            System.err.println("Error: " + error.getMessage());
            System.exit(2);
        } catch (IOException error) {
            System.err.println("Error de escritura: " + error.getMessage());
            System.exit(1);
        }
    }

    private static String valorRequerido(String[] args, int indice, String argumento) {
        if (indice >= args.length) {
            throw new IllegalArgumentException("falta el valor para " + argumento);
        }
        return args[indice];
    }

    private static void mostrarAyuda() {
        System.out.println("Uso: java -cp java Main [opciones]");
        System.out.println("  --sizes N1,N2,...  numeros de candidatos (por defecto: 1000,5000,10000)");
        System.out.println("  --seed S           semilla del LCG (por defecto: 12345)");
        System.out.println("  --output-dir R     carpeta de salida (por defecto: resultados/java)");
        System.out.println("  --help             muestra esta ayuda");
    }
}
