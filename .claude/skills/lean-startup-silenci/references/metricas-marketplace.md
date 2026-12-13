# Métricas de Silenci (contabilidad de la innovación)

Las métricas de la sección 1 son las del libro aplicadas a Silenci. Las de la sección 2 son **práctica habitual de marketplaces** (no vienen del libro) y deben usarse con la misma disciplina: línea base, cohortes y umbral fijado de antemano. No hay benchmarks universales: **define el umbral con los propios datos** y la decisión que quieres tomar. Contenido:

1. [Principios](#1-principios)
2. [Embudos por lado del mercado](#2-embudos-por-lado-del-mercado)
3. [Liquidez y economía](#3-liquidez-y-economía)
4. [Cohortes](#4-cohortes)
5. [Motores de crecimiento y qué medir en cada uno](#5-motores-de-crecimiento-y-qué-medir-en-cada-uno)
6. [Métricas de vanidad que evitar](#6-métricas-de-vanidad-que-evitar)

## 1. Principios

- **Una métrica que importa por etapa** (la "métrica ancla") y 2-4 de apoyo. Demasiadas métricas diluyen la decisión.
- **Accionable, accesible, auditable**: cada cifra debe poder explicarse en una frase y reconstruirse desde datos reales (reservas, pagos, registros), no desde estimaciones.
- **Siempre por cohorte** (semana de registro del anfitrión o del participante) y no como total acumulado.
- **Línea base primero**: la primera medición no es un fracaso ni un éxito; es el punto de comparación.
- Antes de cada experimento, anota **métrica, valor actual, umbral de éxito y fecha de lectura**.

## 2. Embudos por lado del mercado

### Oferta: anfitriones
`contactado → responde → entrevista/demo → se registra → publica un evento o estancia → recibe su primera reserva → vuelve a publicar`
- Conversión entre cada paso y **tiempo hasta publicar**.
- **Anfitriones activos** = los que han publicado algo con fecha futura o han recibido una reserva en los últimos 30 días (define y documenta tu criterio).
- Motivos de abandono (pregunta directa, anota textual).

### Demanda: participantes
`visita → se registra → ve un evento → intención de reservar (clic en reservar/lista de espera) → reserva pagada → asiste → valora → repite`
- Conversión por paso, **coste por registro y por reserva** por canal, y **asistencia real** (no solo reserva).
- **Repetición**: % de participantes que reserva una segunda vez en 60-90 días.

### Capa social (encuentros y comunidad)
- % de participantes que se une a un encuentro o grupo, que invita a alguien, que vuelve por la comunidad. Es la base del posible motor **viral**; mide cuántas invitaciones salen y cuántas se convierten.

## 3. Liquidez y economía

*(Práctica de marketplaces; no es del libro.)*
- **Liquidez de la oferta**: % de anuncios/eventos con al menos una reserva en el periodo (por ejemplo 30 días). Si es baja, falta demanda o los anuncios no son atractivos.
- **Liquidez de la demanda**: % de búsquedas o visitas que acaban en reserva (o en lista de espera cubierta).
- **Tiempo hasta la primera reserva** de un anfitrión nuevo.
- **Ocupación media** de los eventos publicados.
- **Volumen bruto de reservas (GMV)**, **tasa de comisión (take rate)** e **ingresos netos** por cohorte.
- **Margen de contribución por reserva** = comisión − costes variables (pasarela de pago, atención, reembolsos).
- **LTV/CAC** por lado: valor de vida del cliente frente al coste de adquirirlo; **plazo de recuperación** (*payback*). Con pocos datos son estimaciones; márcalas así.
- **Reclamaciones y cancelaciones** como medida de confianza del mercado.

## 4. Cohortes

Tabla básica: filas = semana en que el cliente empezó; columnas = semanas desde entonces (0, 1, 2, ...); celdas = % que sigue activo (ha reservado, asistido o interactuado, según la métrica). Si una cohorte nueva retiene mejor que la anterior tras un cambio, hay una pista causal; si todas son iguales, el cambio no movió el motor. Calcúlala con `scripts/calc.py cohorts`.

## 5. Motores de crecimiento y qué medir en cada uno

| Motor | Hipótesis a probar | Métricas | Cuándo encaja en Silenci |
|---|---|---|---|
| **Pegajoso** | La gente repite | Retención por cohorte, repetición a 60-90 días, abandono | Si los participantes repiten por la práctica o la comunidad |
| **Viral** | Los usuarios traen a otros por el propio uso | Invitaciones por usuario `i`, conversión de invitaciones `c`, coeficiente `K = i × c`, tiempo del ciclo | Si los encuentros y la capa social generan invitaciones naturales |
| **De pago** | Podemos comprar clientes con margen | CAC por canal, LTV, plazo de recuperación | Solo cuando LTV > CAC con datos reales |

**Elige uno primero.** Mezclarlos desde el principio impide saber qué funcionó.

## 6. Métricas de vanidad que evitar

Registros acumulados, descargas acumuladas, visitas totales, "seguidores", número de anfitriones contactados (si no se miden las conversiones), reservas totales sin cohorte. Sirven para presentar, no para decidir.
