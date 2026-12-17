<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1010 logo"></p>

# ARA 1010 — Monitor de Océanos

[English](README.md) · [Português](README.pt-BR.md) · [**Español**](README.es.md)

![demo](assets/demo.gif)

> Tus boyas en un panel de puente: temperatura, pH, olas y marea, con alertas que puedes auditar.

ARA 1010 vigila una pequeña red de boyas oceánicas a partir de lecturas que **tú** aportas (tus instrumentos, una exportación de hoja de cálculo, el diario del puerto). Cada boya recibe un estado — ok, atención o alerta — con umbrales simples y documentados: anomalía de temperatura frente a la media estacional, pH (acidificación), altura significativa de olas, anomalía de marea y oxígeno disuelto. Sin satélites ni nube: funciona por completo en tu máquina.

## Qué hace

- **Panel de boyas** — una tarjeta por boya con temperatura grande, anomalía, pH, olas, marea y oxígeno.
- **Alertas auditables** — cada aviso nombra su umbral; sin caja negra.
- **Resumen de la red** — conteos ok/atención/alerta, temperatura y pH medios, olas máximas, boya más cálida.
- **Interfaz trilingüe** — inglés (predeterminado), portugués y español, preferencia guardada en tu navegador.
- **API local + CLI** — `POST /api/monitor` o archivo JSON con tus lecturas.

## Demostración

```console
$ ./bin/ara1010 demo
ARA 1010 — Ocean Monitor · demo (fictional buoys, 2026-12-17)
Boia Norte         27.8 °C (+2.2)  pH 7.92  waves 1.8 m  [alert]
    - [alert] Sea temperature well above seasonal baseline (2.2)
    - [warn] Low pH — acidification watch (7.92)
...
network: 4 buoys · 2 ok · 0 warn · 2 alert · mean 26.18 °C · mean pH 7.945 · max waves 4.6 m
```

<p align="center"><img src="assets/print.png" width="820" alt="Monitor de Océanos screenshot"></p>

<p align="center"><img src="assets/grafico.svg" width="720" alt="Gráfico del panel de la demo generado por el propio código"></p>

## Cómo ejecutarlo

```console
./bin/ara1010 demo                      # boyas ficticias de la demo
./bin/ara1010 monitor exemplo/boias.json  # tus lecturas (JSON)
./bin/ara1010 grafico assets/grafico.svg  # regenera el gráfico
./bin/ara1010 serve                     # http://127.0.0.1:10100
make check                               # pruebas + diff del gráfico
```

Requiere Python 3.10+ (solo biblioteca estándar, cero dependencias). El servidor escucha solo en `127.0.0.1:10100`.

## API

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1010","porta":10100}` |
| `GET /api/demo` | Boyas de la demo evaluadas + resumen de la red |
| `POST /api/monitor` | `{"buoys":[...]}` → estado, alertas y resumen |

## Pruebas

```console
make check
```

unittest cubre el resumen de la demo, umbrales de alerta, gráfico determinista, API HTTP, claves idénticas en los diccionarios EN/PT/ES y README interenlazados.

## Privacidad

Local y privado: las lecturas nunca salen de tu máquina, sin peticiones externas, CDNs ni telemetría; el servidor solo escucha en `127.0.0.1`.

## Límites honestos

Los umbrales son simples y las lecturas valen lo que valen tus instrumentos. Este panel **no** sustituye a los servicios oficiales oceanográficos, meteorológicos o de seguridad marítima, los avisos de navegación, las tablas de mareas de la autoridad hidrográfica ni el criterio de la capitanía. **Nunca navegues solo con esta página.**

## Licencia

MIT © 2026 allyxzs — úsalo, haz un fork, vigila el mar.
