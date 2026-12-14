# Matriz de cumplimiento — API JSONPlaceholder

Fecha de verificación: 14-dic-2026. Entorno: Windows 11, PowerShell, Python 3.12.10, requests 2.32.5.

**Estado de la evidencia:** cada fila indica la prueba o comando que la respalda. «Completo» significa que se verificó con ejecución real, no solo con lectura del código.

## 1. Instrucciones del profesor y etapas

Antes de declarar cumplimiento hay que confirmar qué pidió exactamente el profesor. Lo encontrado:

| Fuente | Resultado |
|---|---|
| Carpeta local del repositorio y disco | No hay instrucciones de la actividad JSONPlaceholder. |
| `OneDrive\Documentos\TI3021_U2_EF01_GUIA.docx` y `TI3021_U4_ES_GUIA.docx` | Son guías del curso TI3021, pero describen el proyecto **Viajes Aventura** (evaluación formativa y ES4), no JSONPlaceholder. No sirven como rúbrica de esta actividad. |
| Repositorio de referencia `baileytorch/IEC_N2_C1_API` | Tiene un README con los grupos a implementar y una «Lista de revisión» de 10 puntos. Es una referencia del profesor, no una rúbrica oficial. Se usa como guía en esta matriz. |
| Seis etapas o entregas | **No confirmadas.** No se han inventado. |
| Rúbrica de evaluación | **No disponible.** |

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| A1 | Localizar las instrucciones originales | Búsqueda en el disco, OneDrive y el repositorio de referencia | Ver lista anterior | Pendiente | Pedir al usuario el PDF o las instrucciones de la actividad JSONPlaceholder |
| A2 | Identificar las seis etapas reales | No confirmadas | — | Pendiente | Depende del punto A1 |
| A3 | Matriz de requisitos contra la rúbrica | Esta matriz usa el traspaso y la lista de revisión de la referencia | Este documento | Parcial | Repetir la matriz con la rúbrica real cuando exista |

## 2. Operaciones (30 combinaciones)

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| B1 | Seleccionar los seis recursos desde el menú principal | `presentación/menu_api.py` | `TestMenu.test_muestra_y_selecciona_los_seis_recursos`; ejecución manual en PowerShell | Completo | — |
| B2 | Cinco operaciones por recurso (GET, GET por ID, POST, PUT, DELETE) | `negocio/negocio_<recurso>.py` → `negocio_recursos.py` | `TestTreintaOperaciones` (30 subpruebas) | Completo | — |
| B3 | Comprobación contra la API real de las 30 operaciones | `tests/verificar_en_vivo.py` | `py -m tests.verificar_en_vivo` → 32 de 32 correctas (30 operaciones + 2 negativas), código de salida 0 | Completo | — |
| B4 | URL, método, parámetros, ID y cuerpo correctos | Se verifican en cada subprueba | `assert_called_once_with(metodo, url, json=cuerpo, timeout=10)` | Completo | — |
| B5 | Respuesta esperada y respuesta 204 o vacía | `ClienteAPI.solicitar` devuelve `None`; el menú informa «sin contenido» | `test_204_devuelve_none`, `test_respuesta_200_sin_contenido_devuelve_none`, `test_delete_sin_contenido_avisa_en_vez_de_mostrar_null` | Completo | — |
| B6 | Manejo de errores HTTP por operación | Errores convertidos en `ErrorAPI` | `test_404_mensaje_claro`, `test_500_se_informa_con_codigo`, `test_error_http_se_informa_y_el_menu_sigue` | Completo | — |

**Nota de JSONPlaceholder:** el DELETE de un ID inexistente responde `200`, pero el PUT responde `404`. El código maneja ambos casos sin error. Está documentado en el README.

## 3. Validaciones

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| C1 | IDs enteros positivos | `validar_id` acepta `int` o texto de dígitos | `test_ids_validos`, `test_ids_invalidos` | Completo | — |
| C2 | Rechazar booleanos como IDs | Se rechazan `True` y `False` | `test_ids_invalidos` | Completo | — |
| C3 | Rechazar decimales como IDs | **Corregido**: antes `2.9` se convertía en `2` en silencio | `test_ids_invalidos`, `test_put_rechaza_id_decimal_sin_llamar_a_la_api` | Completo | — |
| C4 | PUT usa el ID validado | **Corregido**: antes `actualizar` enviaba `posts/ 3 ` y `posts/2.9` | `test_put_usa_el_id_validado_no_el_texto_original` | Completo | — |
| C5 | Campos obligatorios de cada recurso | `auxiliares/recursos.py` | `test_campos_obligatorios_de_cada_recurso` | Completo | — |
| C6 | Campos desconocidos y `id` en POST | Se rechazan | `test_campos_no_permitidos`, `test_post_con_id_se_rechaza` | Completo | — |
| C7 | Tipos de datos (IDs, texto, booleanos) | `validar_datos` | `test_referencias_enteros_positivos`, `test_textos_no_vacios`, `test_completed_debe_ser_booleano` | Completo | — |
| C8 | Correos electrónicos | **Nuevo**: formato `nombre@dominio.ext` | `test_email_con_formato` | Completo | — |
| C9 | URLs (`url`, `thumbnailUrl`) | **Nuevo**: deben empezar por `http://` o `https://` | `test_urls_de_fotos` | Completo | — |
| C10 | `website` de users | **Nuevo**: dominio con o sin esquema, porque la API devuelve `hildegard.org` | `test_website_admite_dominio_sin_esquema_como_jsonplaceholder` | Completo | — |
| C11 | Estructura real de `address` y `company` en users | **Nuevo**: claves permitidas, valores de texto, `geo.lat`/`geo.lng` numéricos | `test_users_address_y_company_estructura_real`, `test_users_admite_subconjunto_de_campos_anidados` | Completo | — |
| C12 | Booleanos de `todos` | `completed` debe ser `true` o `false` | `test_completed_debe_ser_booleano` | Completo | — |
| C13 | Valores nulos | Los campos de texto no admiten `null`; el objeto `address` vacío se rechaza | `test_textos_no_vacios`, `test_users_address_y_company_estructura_real` | Completo | Decisión tomada: `null` no se acepta. Confirmar si el profesor lo quiere distinto |

## 4. Cliente HTTP

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| D1 | Timeout configurable | `ClienteAPI(timeout=...)`; el menú usa 10 s | `test_timeout_configurable_llega_a_la_sesion`, `test_timeout_se_informa` | Completo | La interfaz de consola no permite cambiarlo |
| D2 | Errores de conexión | `ErrorAPI` con mensaje claro | `test_error_de_conexion_se_informa` | Completo | — |
| D3 | Errores HTTP | `ErrorAPI` con código | `test_404_mensaje_claro`, `test_500_se_informa_con_codigo` | Completo | — |
| D4 | Respuestas 204 y vacías | Devuelven `None` | `test_204_devuelve_none` | Completo | — |
| D5 | JSON inválido | `ErrorAPI` «La API devolvió JSON inválido.» | `test_json_invalido_se_informa` | Completo | — |
| D6 | Cierre de sesiones | **Corregido**: el menú cierra la sesión en `finally` | `test_salir_de_inmediato_cierra_la_sesion`, `test_error_http_se_informa_y_el_menu_sigue` | Completo | — |
| D7 | No ocultar errores inesperados | Se muestran con su tipo; no se silencian | `test_errores_inesperados_no_se_ocultan` | Completo | — |

## 5. Pruebas automatizadas

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| E1 | `unittest` y `unittest.mock`, sin Internet | Sesión HTTP simulada con `requests.Response` reales | `py -m unittest discover -s tests -v` → 49 pruebas OK | Completo | — |
| E2 | Pruebas de GET, GET por ID, POST, PUT y DELETE de cada recurso | `TestTreintaOperaciones` | 30 subpruebas | Completo | — |
| E3 | Pruebas de validaciones, errores, timeout, conexión, JSON inválido, 204, vacías, objetos anidados y booleanos | `TestValidaciones`, `TestClienteAPI`, `TestServicioRecursos` | 49 pruebas en total | Completo | — |
| E4 | Las pruebas detectan defectos reales (no son verdes falsos) | Se ejecutaron contra el código del commit anterior | **14 de 49 fallan** con el código anterior (incluido el cierre del menú con `²`) | Completo | — |
| E5 | Las pruebas no simulan ejecuciones que no ocurrieron | Se reporta solo lo ejecutado | Salidas de esta matriz | Completo | — |

## 6. Menú de consola

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| F1 | Seleccionar recurso, operación, volver y salir | Menú de dos niveles | `TestMenu` y ejecución manual (`@('6','2','1','0','0') \| py main.py`) | Completo | — |
| F2 | JSON inválido, ID incorrecto, campos incorrectos, error de red | Mensajes `Error: ...` y el menú sigue | `test_post_con_json_invalido_no_llama_al_servicio`, `test_id_invalido_con_servicio_real_no_consulta_la_red`, `test_error_http_se_informa_y_el_menu_sigue` | Completo | — |
| F3 | El menú no se cierra inesperadamente | **Corregido**: antes EOF y Ctrl+C mostraban traceback; también `²` cerraba el menú | `test_entrada_cerrada_sale_limpio`, `test_ctrl_c_sale_limpio`, `test_opcion_de_recurso_invalida`; ejecución manual con entrada cerrada | Completo | — |
| F4 | Mensajes claros | Se revisaron todos los mensajes | Ejemplos en el README | Completo | — |
| F5 | Ejecución desde Windows PowerShell | `cd .\jsonplaceholder-api`, `py -m pip install -r requirements.txt`, `py main.py` | Ejecutado en esta sesión | Completo | — |

## 7. Arquitectura

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| G1 | Separación auxiliares, negocio, presentación y pruebas | Carpetas separadas | Árbol en el README | Completo | — |
| G2 | Sin duplicación innecesaria | Los seis módulos `negocio_<recurso>.py` son casi idénticos. Son el diseño pedido en el traspaso, pero no los usa el menú | — | Parcial | Decidir con el profesor si se mantienen los seis módulos o solo el servicio genérico |
| G3 | Sin frameworks innecesarios | Solo `requests` | `requirements.txt` | Completo | — |

## 8. Documentación

| ID | Requisito | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|---|
| H1 | README: objetivo, requisitos, instalación, ejecución, estructura, recursos, ejemplos, CRUD, errores, pruebas y limitaciones | `jsonplaceholder-api/README.md` | Documento revisado | Completo | — |
| H2 | `docs/API.md`: contrato, esquemas, ejemplos por recurso y errores | `jsonplaceholder-api/docs/API.md` | Documento revisado | Completo | — |
| H3 | Limitaciones de JSONPlaceholder | README, sección «Limitaciones» | Comportamientos verificados con `curl` (DELETE 200, PUT 404, rangos de IDs) | Completo | — |

## 9. GitHub

| ID | Requisito | Estado | Acción necesaria |
|---|---|---|---|
| I1 | Todos los archivos publicados | Pendiente | Confirmar tras el push |
| I2 | Viajes Aventura sin daños | Completo | Verificado: `git diff HEAD` no muestra cambios fuera de `jsonplaceholder-api/`; `viajes_aventura.db` sigue ignorado y sin versionar |
| I3 | Sin temporales ni secretos | Completo | `__pycache__` y `*.db` están en `.gitignore` |
| I4 | Workflow de GitHub Actions funciona | Pendiente | Confirmar la ejecución del commit final |
| I5 | README principal enlaza al proyecto | Completo | Commit `a515380` |
| I6 | Rama principal actualizada | Pendiente | Hacer push a `main` |

## 10. Criterios de finalización del traspaso

| # | Criterio | Estado |
|---|---|---|
| 1 | Revisar las instrucciones reales del profesor | Pendiente (ver sección 1) |
| 2 | Identificar las seis etapas reales | Pendiente (ver sección 1) |
| 3 | Completar la matriz de requisitos | Parcial: falta la rúbrica real |
| 4 | Las 30 operaciones implementadas y probadas | Completo |
| 5 | Validaciones completas | Completo |
| 6 | Cliente HTTP maneja errores | Completo |
| 7 | El menú funciona | Completo |
| 8 | Pruebas automatizadas pasan | Completo (49/49) |
| 9 | GitHub Actions verde en el commit final | Pendiente |
| 10 | Documentación completa | Completo |
| 11 | Ejecución desde Windows PowerShell | Completo |
| 12 | Viajes Aventura intacto | Completo |

## Preguntas para confirmar

1. ¿Puede compartir el PDF o las instrucciones de la actividad de JSONPlaceholder y la rúbrica? Sin ellos no se pueden confirmar las seis etapas.
2. ¿El profesor quiere que el menú use los seis módulos `negocio_<recurso>.py`, o que use solo el servicio genérico? Hoy el menú usa el servicio genérico.
3. ¿Se acepta `null` en los campos de texto? Hoy se rechaza.
