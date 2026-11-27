package modelo;

import java.util.List;

/** Distribucion objetivo f(x) = (k + 1) x^k en [0, 1] con propuesta g(x) = 1. */
public final class Distribucion {
    public static final Distribucion PRINCIPAL = new Distribucion("f(x) = 2x", 1);
    public static final Distribucion COMPLEMENTARIA = new Distribucion("f(x) = 3x^2", 2);
    public static final List<Distribucion> DISTRIBUCIONES = List.of(PRINCIPAL, COMPLEMENTARIA);

    private final String nombre;
    private final int exponente;

    public Distribucion(String nombre, int exponente) {
        if (exponente < 0) {
            throw new IllegalArgumentException("el exponente debe ser mayor o igual que cero");
        }
        this.nombre = nombre;
        this.exponente = exponente;
    }

    public String getNombre() {
        return nombre;
    }

    /** M = max f(x) / g(x) = k + 1. */
    public double getM() {
        return exponente + 1;
    }

    public double getEficienciaTeorica() {
        return 100.0 / getM();
    }

    public double f(double x) {
        if (x < 0 || x > 1) {
            return 0.0;
        }
        return (exponente + 1) * Math.pow(x, exponente);
    }

    public double g(double x) {
        return (x < 0 || x > 1) ? 0.0 : 1.0;
    }
}
