package modelo;

public final class Estadisticas {
    public final double lambda;
    public final double mediaTeorica;
    public final double mediaExperimental;
    public final double errorMedia;
    public final double varianzaTeorica;
    public final double varianzaExperimental;
    public final double errorVarianza;

    private Estadisticas(double lambda, double mediaTeorica, double mediaExperimental,
                         double varianzaTeorica, double varianzaExperimental) {
        this.lambda = lambda;
        this.mediaTeorica = mediaTeorica;
        this.mediaExperimental = mediaExperimental;
        this.errorMedia = errorPorcentual(mediaExperimental, mediaTeorica);
        this.varianzaTeorica = varianzaTeorica;
        this.varianzaExperimental = varianzaExperimental;
        this.errorVarianza = errorPorcentual(varianzaExperimental, varianzaTeorica);
    }

    /** Media 1/lambda y varianza 1/lambda^2 frente a las medidas de la muestra. */
    public static Estadisticas exponencial(double[] muestra, double lambda) {
        TransformadaInversa.validarLambda(lambda);
        return new Estadisticas(lambda, 1.0 / lambda, media(muestra),
                1.0 / (lambda * lambda), varianza(muestra));
    }

    /** Media 1/2 y varianza 1/12 de U(0,1). */
    public static Estadisticas uniforme(double[] muestra) {
        return new Estadisticas(Double.NaN, 0.5, media(muestra), 1.0 / 12.0, varianza(muestra));
    }

    public static double media(double[] valores) {
        if (valores.length == 0) {
            throw new IllegalArgumentException("la muestra esta vacia");
        }
        double suma = 0.0;
        for (double valor : valores) {
            suma += valor;
        }
        return suma / valores.length;
    }

    /** Varianza muestral con denominador n - 1. */
    public static double varianza(double[] valores) {
        if (valores.length < 2) {
            throw new IllegalArgumentException("se necesitan al menos dos valores");
        }
        double media = media(valores);
        double suma = 0.0;
        for (double valor : valores) {
            double diferencia = valor - media;
            suma += diferencia * diferencia;
        }
        return suma / (valores.length - 1);
    }

    public static double errorPorcentual(double experimental, double teorico) {
        return Math.abs(experimental - teorico) / Math.abs(teorico) * 100.0;
    }
}
