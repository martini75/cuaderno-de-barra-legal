# Plantillas de seguimiento

Úsalas tal cual para crear `silenci-lean/` la primera vez y para dar los resultados en la conversación si el usuario no quiere ficheros. Fecha siempre cada entrada (AAAA-MM-DD). Contenido:

1. [00-estado.md](#1-00-estadomd)
2. [01-supuestos.md](#2-01-supuestosmd)
3. [Ficha de experimento](#3-ficha-de-experimento-02-experimentosmd)
4. [03-metricas.md](#4-03-metricasmd)
5. [Revisión semanal](#5-revisión-semanal)
6. [Memo de pivotar o perseverar](#6-memo-de-pivotar-o-perseverar-04-decisionesmd)
7. [Post-mortem con los 5 porqués](#7-post-mortem-con-los-5-porqués)
8. [05-backlog.md](#8-05-backlogmd)

## 1. 00-estado.md

```markdown
# Estado de Silenci
- Última actualización: AAAA-MM-DD
- Etapa actual: (problema | solución | primer MVP | tracción | escala) y por qué
- Métrica ancla actual: ... (valor: ..., desde: AAAA-MM-DD)
- Supuesto más arriesgado sin validar: ...
- Foco de estas 2 semanas (máx. 1-2 cosas): ...
- Próxima reunión de pivotar o perseverar: AAAA-MM-DD
- Horas disponibles/semana (cada cofundador): ...
- Presupuesto disponible: ... €
```

## 2. 01-supuestos.md

| # | Lado (oferta/demanda/social) | Tipo (valor/crecimiento) | Supuesto (frase falsable) | Riesgo (1-5) | Impacto (1-5) | Coste de probarlo | Evidencia actual | Estado |
|---|---|---|---|---|---|---|---|---|
| S1 | | | | | | | | sin probar / en prueba / validado / refutado |

Prioridad = riesgo × impacto, desempatando por lo barato que sea probarlo.

## 3. Ficha de experimento (02-experimentos.md)

```markdown
## EXP-001 · título corto
- Fecha inicio / lectura: AAAA-MM-DD / AAAA-MM-DD
- Responsable: ...
- Supuesto que prueba: S?
- Hipótesis (falsable): "Si hacemos ..., entonces ... porque ..."
- MVP: (tipo y qué se hace exactamente)
- Muestra y duración: ...
- Métrica principal y valor actual (línea base): ...
- Umbral de éxito (fijado antes): ...
- Decisión que cambia: si pasa → ...; si no pasa → ...
- Coste: ... horas, ... €
- Resultado (rellenar en la fecha de lectura): datos reales
- Aprendizaje: ...
- Decisión: (seguir / ajustar / pivotar / parar) y siguiente experimento
```

## 4. 03-metricas.md

Una tabla por lado del mercado, una fila por semana, y la tabla de cohortes cuando haya datos.

| Semana | Métrica ancla | Embudo oferta (contactados→activos) | Embudo demanda (visitas→reservas) | Liquidez (% anuncios con reserva) | Gasto | Horas | Notas |
|---|---|---|---|---|---|---|---|

Anota **cómo se calcula** cada métrica la primera vez (definición de "activo", "reserva", etc.) para que sea auditable.

## 5. Revisión semanal

```markdown
# Revisión semanal AAAA-MM-DD
1. Qué aprendimos (con datos): ...
2. Experimentos cerrados y decisión de cada uno: ...
3. Métricas de la semana vs. línea base / semana anterior: ...
4. Qué no salió como esperábamos y por qué (5 porqués si pesa): ...
5. Siguiente experimento (ficha) y tamaño del lote: ...
6. Acciones: quién / qué / para cuándo
7. ¿Hay algo que sea materia reservada y requiera decidir juntos? ...
```

## 6. Memo de pivotar o perseverar (04-decisiones.md)

```markdown
# Decisión AAAA-MM-DD · pivotar o perseverar
- Periodo revisado: ... ciclos / ... semanas
- Línea base y valor actual de la métrica ancla: ...
- Experimentos del periodo y qué movieron: ...
- Evidencia de la hipótesis de valor (comportamiento real): ...
- Evidencia de la hipótesis de crecimiento (motor): ...
- Opciones: perseverar / pivote tipo ...
- Recomendación y razones: ...
- Qué se conserva si pivotamos: ...
- ¿Es materia reservada del pacto? (sí/no, cláusula): ...
- Decisión final y fecha: ...
- Conformidad de ambos cofundadores: (nombre y fecha de cada uno)
```

## 7. Post-mortem con los 5 porqués

```markdown
# Post-mortem AAAA-MM-DD · síntoma
- Qué pasó (hechos, sin culpas): ...
- ¿Por qué? 1 → 2 → 3 → 4 → 5 (cada respuesta es una causa del paso anterior; para al llegar a una causa del proceso)
- Causa raíz: ...
- Corrección proporcional al problema: ...
- Cómo comprobaremos que funciona (métrica y fecha): ...
```

## 8. 05-backlog.md

Lista ordenada por valor de aprendizaje. Para cada ítem: hipótesis que prueba, esfuerzo estimado (horas) y dependencias. Revisa el orden cada semana y elimina lo que ya no responda a una hipótesis viva.
