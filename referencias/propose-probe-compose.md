# Probar reglas de humanización contra la línea base

Ideas cosechadas de google-research/harness2 (Apache 2.0); textos y
método propios, sin instalar ni ejecutar código ajeno.

Una regla nueva de humanización no entra porque suena bien: se
propone con hipótesis y métrica (densidad de patrones por 200
palabras), se prueba sobre el mismo texto contra la versión
anterior, y solo se compone si baja la densidad sin romper el
sentido, verificado por alguien distinto de quien propuso la regla.

- Presupuesto de sondas: S=1, M=3, L=5 textos de prueba según el
  tamaño del cambio. Citas textuales y bloques de código se ignoran
  en la medición, como ya hace el puntaje de la casa.
- Las reglas que protegen divulgación de IA y tono nunca se
  autoeditan: exigen verificador distinto y aprobación explícita.
- Cada regla adoptada o descartada deja lección con evidencia:
  texto, puntaje antes/después y veredicto.
