package modelo;

public final class AceptacionRechazo {

    private AceptacionRechazo() {
    }

    public static final class Resultado {
        public final Distribucion distribucion;
        public final double[] candidatos;
        public final double[] uniformes;
        public final boolean[] aceptado;
        public final int aceptados;

        Resultado(Distribucion distribucion, double[] candidatos, double[] uniformes,
                  boolean[] aceptado, int aceptados) {
            this.distribucion = distribucion;
            this.candidatos = candidatos;
            this.uniformes = uniformes;
            this.aceptado = aceptado;
            this.aceptados = aceptados;
        }

        public int getGenerados() {
            return candidatos.length;
        }

        public int getRechazados() {
            return candidatos.length - aceptados;
        }

        /** E = NA / NG * 100. */
        public double getEficiencia() {
            return aceptados / (double) candidatos.length * 100.0;
        }
    }

    /**
     * Genera N candidatos X ~ g y un U por candidato (tomados de forma alternada del LCG)
     * y acepta X cuando U <= f(X) / (M g(X)).
     */
    public static Resultado ejecutar(Distribucion distribucion, int n, long semilla) {
        if (n <= 0) {
            throw new IllegalArgumentException("el numero de candidatos debe ser mayor que cero");
        }
        LCG lcg = new LCG(semilla);
        double[] candidatos = new double[n];
        double[] uniformes = new double[n];
        boolean[] aceptado = new boolean[n];
        int aceptados = 0;

        for (int i = 0; i < n; i++) {
            double x = lcg.siguienteUniforme();
            double u = lcg.siguienteUniforme();
            double razon = distribucion.f(x) / (distribucion.getM() * distribucion.g(x));
            candidatos[i] = x;
            uniformes[i] = u;
            if (u <= razon) {
                aceptado[i] = true;
                aceptados++;
            }
        }
        return new Resultado(distribucion, candidatos, uniformes, aceptado, aceptados);
    }
}
