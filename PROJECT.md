3. GrantRadar
Descubridor inteligente de subvenciones y fondos.
Potencial muy alto
Dificultad baja-media
Problema: Muchas organizaciones pierden oportunidades de recibir fondos porque desconocen los programas disponibles o sus fechas de vencimiento.
Descripción: La aplicación recopilaría convocatorias de subvenciones gubernamentales y fundaciones privadas.
Una organización podría especificar su misión, ubicación, industria, población que atiende y tipo de proyecto. El sistema identificaría las subvenciones potencialmente compatibles.
Input:
•	Grants.gov
•	Portales de fundaciones privadas.
•	Páginas de instituciones gubernamentales.
•	Convocatorias y documentos PDF.
Procesamiento:
•	Clasificación de subvenciones.
•	Extracción de cantidades disponibles.
•	Análisis preliminar de elegibilidad.
•	Identificación de fechas límite.
•	Cálculo de compatibilidad.
Output:
•	Lista personalizada de subvenciones.
•	Cantidad de fondos anunciada.
•	Requisitos preliminares.
•	Calendario de solicitudes.
•	Notificaciones de nuevas oportunidades.
Mercado existente: Instrumentl ofrece servicios de búsqueda y gestión de subvenciones desde $299 mensuales con pago anual. Grants.gov también dispone de canales RSS públicos, lo cual facilita considerablemente el desarrollo inicial. 
Instrumentl Grant Platform+1
Monetización propuesta: $19–49 mensuales.
Otros nombres: FundingScout, GrantMatch, FundFinder Pro.

## Tarea 1. Perfil de la organización

Aplicación local en español con Python 3.14 y Streamlit. El formulario pide cinco campos de texto obligatorios: misión, ubicación, industria, población atendida y tipo de proyecto. Un envío válido actualiza el resumen y conserva el perfil en memoria durante la sesión. Esta tarea solo requiere Streamlit. Consulta [README.md](README.md) para instalar y ejecutar la aplicación.

## Tarea 2. Buscar convocatorias en Grants.gov

La búsqueda manual por palabra clave muestra hasta 20 convocatorias publicadas con título, agencia, cierre y enlace oficial. Se usa [Search2](https://www.grants.gov/api/common/search2) con la biblioteca estándar de Python. El perfil permanece en la sesión y no participa en la consulta.

## Tarea 3. Mi Organización

Dos pestañas horizontales separan Buscar Subvenciones y Mi Organización. Desde esta versión un perfil único se guarda en SQLite local mediante sqlite3 de Python. Los cinco campos se recuperan al reiniciar, se editan juntos y solo se borran tras confirmar. El perfil sigue fuera de las consultas a Grants.gov.

## Tarea 4. Afinidad con el perfil

Mi Organización tiene un sexto campo opcional, «Palabras de afinidad (en inglés)». Ahí se escriben palabras o frases separadas por comas, con o sin comillas, por ejemplo `'mental health', 'housing'`. Los cinco campos obligatorios solo describen a la organización. En Buscar Subvenciones, la opción «Ordenar por afinidad con mi perfil» busca cada término completo, con sus palabras juntas y en orden, en el título de cada convocatoria. La comparación se hace en el equipo. El término igual a la palabra buscada no cuenta. Cada ficha muestra cuántos términos coinciden y cuáles. Las fichas con más coincidencias aparecen primero, y las demás siguen visibles y numeradas. La afinidad no confirma la elegibilidad. A Grants.gov solo se envía la palabra clave, que debe escribirse en inglés. Una base creada antes de este cambio recibe la columna nueva sin perder el perfil. El proyecto admite hasta 7 tareas.
