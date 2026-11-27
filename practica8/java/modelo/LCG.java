package modelo;

public class LCG {
    public static final long A = 1664525L;
    public static final long C = 1013904223L;
    public static final long M = 1L << 32;
    public static final long SEMILLA = 12345L;

    private long estado;

    public LCG() {
        this(SEMILLA);
    }

    public LCG(long semilla) {
        if (semilla < 0 || semilla >= M) {
            throw new IllegalArgumentException("la semilla debe cumplir 0 <= semilla < m");
        }
        this.estado = semilla;
    }

    public long siguiente() {
        estado = (A * estado + C) % M;
        return estado;
    }

    /** Valor uniforme u = x / m en el intervalo [0, 1). */
    public double siguienteUniforme() {
        return siguiente() / (double) M;
    }

    public double[] generarUniformes(int cantidad) {
        if (cantidad <= 0) {
            throw new IllegalArgumentException("cantidad debe ser mayor que cero");
        }
        double[] valores = new double[cantidad];
        for (int indice = 0; indice < cantidad; indice++) {
            valores[indice] = siguienteUniforme();
        }
        return valores;
    }
}
