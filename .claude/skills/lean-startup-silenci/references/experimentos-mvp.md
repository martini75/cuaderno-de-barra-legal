# Experimentos y MVP para Silenci

Catálogo de formas baratas de probar una hipótesis **antes de construir**. Los tipos "vídeo explicativo", "mago de Oz" y "concierge" son los que cita el libro; los demás son aplicaciones prácticas de la misma idea. Contenido:

1. [Cómo elegir el MVP](#1-cómo-elegir-el-mvp)
2. [Catálogo](#2-catálogo)
3. [Tamaños de muestra y lectura de resultados](#3-tamaños-de-muestra-y-lectura-de-resultados)
4. [Ejemplos de experimentos para Silenci](#4-ejemplos-de-experimentos-para-silenci)
5. [Precauciones](#5-precauciones)
6. [Guion de entrevista a anfitriones](#6-guion-de-entrevista-a-anfitriones)

## 1. Cómo elegir el MVP

Pregunta: *¿qué es lo más barato que me da una respuesta fiable a la hipótesis?* Baja por esta escalera y **para en el primer peldaño que baste**:
1. **Conversación** con 5-15 personas del arquetipo (anfitriones o participantes). Aprende cómo resuelven hoy el problema y qué pagarían.
2. **Mensaje o página de captación** (*smoke test*): ¿se apuntan o dejan un depósito?
3. **Servicio manual** (concierge o mago de Oz): se hace a mano y el cliente vive el servicio.
4. **Prototipo clicable** (sin código real) para ver fricciones del flujo.
5. **Funcionalidad mínima en la app**, solo cuando los pasos anteriores sugieren que hay demanda.

Regla: si el experimento exige meses de ingeniería antes de dar datos, **no es un MVP**; redúcelo.

## 2. Catálogo

| MVP | Qué es | Cuándo usarlo | Qué mide |
|---|---|---|---|
| **Entrevista estructurada** | Guion corto con preguntas sobre el pasado (qué hicieron la última vez), no sobre intenciones | Problema y arquetipo | Frecuencia, dolor, alternativas, disposición a pagar |
| **Página de captación (smoke test)** | Una página con la propuesta y un botón de registro o "reservar plaza" | Interés de demanda o de oferta | Conversión visita→registro, coste por registro |
| **Vídeo explicativo** | Vídeo breve que muestra el producto como si existiera (el libro cita el caso Dropbox) | Cuando la idea es difícil de explicar | Registros tras ver el vídeo |
| **Concierge** | Prestar el servicio a mano a pocos clientes (p. ej. organizar y vender un evento sin app) | Solución y valor | Reservas reales, asistencia, satisfacción, tiempo invertido |
| **Mago de Oz** | La app parece real pero la operan personas por detrás (p. ej. publicar eventos manualmente) | Flujo de uso | Uso real del flujo, puntos de fricción |
| **Preventa / lista de espera con depósito** | Reservar antes de que exista | Disposición a pagar | Reservas o depósitos, no "me interesa" |
| **Piloto con N anfitriones** | 3-10 anfitriones publican y se hace seguimiento cercano | Oferta y liquidez | Eventos publicados, reservas por evento, abandono |
| **Evento propio o *pop-up*** | Un encuentro o retiro organizado por los propios cofundadores usando el flujo prototipo | Demanda real | Asistentes, repetición, boca a boca |
| **Prueba A/B** | Dos versiones de mensaje o página con tráfico comparable | Optimizar un paso con volumen suficiente | Diferencia de conversión con intervalo |

## 3. Tamaños de muestra y lectura de resultados

- **Cualitativo** (entrevistas): suele bastar con 5-15 personas del mismo arquetipo para ver patrones repetidos; **la clave es que el patrón se repita**, no el número.
- **Cuantitativo** (A/B): necesita volumen. Calcula el tamaño de muestra con `python3 scripts/calc.py ab-sample`; con tráfico pequeño, usa cambios grandes o prueba en serie (antes/después) y di que es indicio.
- **No mires los resultados antes de la fecha de lectura** y no cambies el umbral después.
- Para decidir con pocos datos, lee **conteos reales** (p. ej. 6 de 10 anfitriones publican en una semana) y escribe lo que ese número permite y no permite concluir.
- Separa **lo que dicen** de **lo que hacen**; pesa más lo segundo (reservas, depósitos, asistencia).

## 4. Ejemplos de experimentos para Silenci

*(Aplicación propia: adáptalos con los datos reales.)*

1. **Oferta**: entrevistar a 10 anfitriones de retiros o eventos de silencio. Hipótesis: ≥ 6 de 10 tienen días con plazas sin vender y publicarían en una plataforma nueva. Éxito: 6/10 lo confirman con un ejemplo concreto y aceptan probarlo.
2. **Demanda**: página de captación con 3 eventos reales y botón "reservar plaza". Hipótesis: ≥ X% de visitantes de un canal concreto deja su email o un depósito. Umbral fijado antes de lanzar.
3. **Concierge de evento**: vender y organizar un evento con un anfitrión usando formularios y pagos manuales. Hipótesis: se llena al ≥ Y% de aforo en Z semanas. Aprendizaje: qué falta en el flujo.
4. **Liquidez**: con 5 anfitriones y 30 días, medir % de anuncios con ≥ 1 reserva y tiempo hasta la primera reserva.
5. **Capa social**: tras un evento, invitar a los asistentes a un encuentro posterior y medir cuántos asisten e invitan a alguien (señal del motor viral).
6. **Disposición a pagar**: probar dos precios o comisiones a dos grupos comparables de anfitriones (con volumen suficiente), midiendo aceptación.

## 5. Precauciones

- **Honestidad con clientes**: no vendas algo que no puedes prestar; en preventas, explica qué es un piloto y devuelve el dinero si no se presta.
- **Datos personales (RGPD)**: pide solo lo necesario, informa de para qué y evita guardar datos sensibles sin necesidad; consulta a un profesional si dudas.
- **Seguridad y responsabilidad**: en eventos y alojamientos pueden aplicar normas de consumo, seguros o licencias; antes de ofrecerlos al público, revisa con un profesional.
- **Sesgo propio**: las actividades de los socios (sus propios eventos o negocios) **no cuentan como validación**; son un caso conocido y, además, pueden ser operaciones vinculadas con condiciones de mercado y aprobación del otro socio según el pacto. Tampoco entrevistes solo a conocidos: mezcla con contactos fríos.
- **Marca**: hasta que la marca esté registrada, evita inversiones fuertes en identidad visual y publicidad con el nombre.

## 6. Guion de entrevista a anfitriones

Plantilla de 45 minutos con **preguntas sobre el pasado** (qué hicieron), no sobre intenciones. Termina siempre con una **petición de compromiso** y anota la respuesta literal.
1. Cuéntame tu último evento: fecha, plazas, cuántas se vendieron, cómo se enteró la gente.
2. ¿Qué haces hoy para llenar un evento? ¿Qué canales y cuánto tiempo por evento?
3. ¿Qué parte te cuesta más: promoción, reservas, pagos, cancelaciones, comunicación?
4. ¿Te han quedado plazas sin vender? ¿Qué pasó y qué te costó?
5. ¿Qué herramientas usas y cuánto pagas por ellas?
6. ¿Has probado alguna plataforma de reservas o eventos? ¿Qué te gustó y qué no?
7. (Sondeo) ¿Cómo preferirías pagar si te trajera reservas: comisión, cuota u otra?
8. (Sondeo) ¿Quién te trae a la mayoría de tus asistentes?
9. **Petición**: "¿Nos envías en los próximos 14 días los datos de tu próximo evento (fecha, aforo, precio, descripción) para publicarlo en el piloto?"

Mide el **compromiso** (envía los datos), no el entusiasmo. Ejemplo completo en `silenci-lean/02-experimentos.md` (EXP-001) si existe.
