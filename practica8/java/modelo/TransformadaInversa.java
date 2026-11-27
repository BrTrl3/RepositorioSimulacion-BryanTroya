package modelo;

public final class TransformadaInversa {
    public static final double LAMBDA_PRINCIPAL = 0.5;
    public static final double[] TASAS = {0.5, 1.0, 2.0};

    private TransformadaInversa() {
    }

    public static void validarLambda(double lambda) {
        if (!(lambda > 0)) {
            throw new IllegalArgumentException("lambda debe ser mayor que cero");
        }
    }

    /** X = -ln(1 - U) / lambda. */
    public static double exponencial(double u, double lambda) {
        if (u < 0.0 || u >= 1.0) {
            throw new IllegalArgumentException("los valores uniformes deben estar en [0, 1)");
        }
        return -Math.log(1.0 - u) / lambda;
    }

    public static double[] exponenciales(double[] uniformes, double lambda) {
        validarLambda(lambda);
        double[] valores = new double[uniformes.length];
        for (int indice = 0; indice < uniformes.length; indice++) {
            valores[indice] = exponencial(uniformes[indice], lambda);
        }
        return valores;
    }

    /** f(x) = lambda * e^(-lambda x). */
    public static double densidad(double x, double lambda) {
        validarLambda(lambda);
        return x < 0 ? 0.0 : lambda * Math.exp(-lambda * x);
    }
}
