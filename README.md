# MotoRápido – Sistema de gestión de órdenes de servicio

Proyecto desarrollado con el marco de trabajo SCRUM para el taller de motos MotoRápido de Don Hernán.
Primera versión de un programa de consola en Python que reemplaza el cuaderno del taller.

## Integrantes y roles

| Integrante | Usuario GitHub | Rol | Responsabilidades |
|---|---|---|---|
| Santiago Cifuentes | [SCC405](https://github.com/SCC405) | Product Owner | Representa a Don Hernán; define la visión; crea, prioriza y refina el Product Backlog; acepta o rechaza las historias en la Sprint Review |
| Cristian Daniel Díaz | [cristian-diaz-95](https://github.com/cristian-diaz-95) | Scrum Master | Facilita las ceremonias; lleva el tablero y el registro de impedimentos y ayuda a resolverlos |
| Jeyson Vargas | [camargojeyson9-ctrl](https://github.com/camargojeyson9-ctrl) | Equipo de desarrollo | Estima las historias; divide el trabajo en tareas; construye el incremento del Sprint 1 en Python |

## Enlaces

- Video de sustentación (YouTube): *pendiente*
- Tablero Kanban (GitHub Projects): https://github.com/users/SCC405/projects/3

## Cómo ejecutar el programa

**Requisitos:** Python 3 (no necesita internet ni instalar librerías; solo usa la biblioteca estándar).

1. Clonar el repositorio:
   ```
   git clone https://github.com/SCC405/Proyecto_SCRUM_VargasJeysonDiazCristianCifuentesSantiago.git
   cd Proyecto_SCRUM_VargasJeysonDiazCristianCifuentesSantiago
   ```
2. Ejecutar el programa:
   ```
   python main.py
   ```
3. Elegir una opción del menú:

| Opción | Qué hace | Historia |
|---|---|---|
| 1 | Registrar cliente | HU-REG-01 |
| 2 | Registrar moto | HU-REG-02 |
| 3 | Abrir orden de servicio | HU-ORD-01 |
| 4 | Cambiar estado de orden | HU-ORD-02 |
| 5 | Consultar estado por placa | HU-CON-01 |
| 0 | Salir | — |

La información se guarda en el archivo `datos.json`, en la misma carpeta del programa, después de cada cambio. Para empezar sin datos, el archivo debe contener `{"clientes": [], "motos": [], "ordenes": []}`.

**Archivos:** `main.py` (menú), `logyca.py` (reglas de cada historia), `datos.py` (guardar y cargar el JSON) y `datos.json` (datos).

## Visión del proyecto

Hoy el taller MotoRápido lleva el control de las motos en un cuaderno: las hojas se mojan o se pierden, no siempre se entiende la letra, los clientes llaman todo el día a preguntar si su moto ya está lista, nadie sabe con certeza qué mecánico tiene cada moto y al final del día es difícil saber cuánto se facturó.

**MotoRápido** es un programa de consola, sencillo y que funciona sin internet en el computador del mostrador, que reemplaza el cuaderno. Permite registrar a los clientes con sus motos, abrir órdenes de servicio, seguir el estado de cada moto desde que llega hasta que se entrega y consultar todo por la placa, sin perder la información cuando se cierra el programa.

### Objetivos

1. Dejar el cuaderno: que los datos de clientes, motos y órdenes queden guardados y no se pierdan.
2. Saber en qué estado va cada moto y qué mecánico la tiene.
3. Responder rápido la pregunta "¿ya está mi moto?" buscando por la placa.
4. Calcular el total a cobrar de cada orden (mano de obra y repuestos) y conocer lo facturado en el día.
5. Conservar el historial de lo que se le ha hecho a cada moto.
6. Que cada persona del taller solo pueda hacer lo que le corresponde.

### Usuarios del sistema

| Usuario | Qué hace en el taller | Qué hace en el sistema |
|---|---|---|
| Laura (mostrador) | Recibe las motos | Registra clientes, motos y órdenes; consulta el estado por placa |
| Mecánicos (3) | Revisan y reparan las motos | Cambian el estado de las motos que tienen asignadas |
| Don Hernán (dueño) | Maneja la plata | Registra repuestos y mano de obra, ve el historial y los reportes |

Los clientes del taller no usan el sistema, pero son los que se benefician cuando Laura les puede responder de inmediato.

### Alcance y restricciones

- Programa de consola en Python; la información se guarda en un archivo JSON.
- Debe funcionar sin conexión a internet en un computador sencillo.
- Debe ser fácil de usar y con mensajes claros, porque los mecánicos no saben mucho de computadores.
- **No incluye:** interfaz gráfica, bases de datos, frameworks ni conexión a internet.
- En este proyecto se construye solo el Sprint 1; el resto del backlog queda planificado.

## Funcionalidades identificadas en la entrevista

Las preguntas de la entrevista con Don Hernán se numeran en el orden en que aparecen:

| # | Pregunta |
|---|---|
| P1 | ¿Cómo funciona hoy el taller? |
| P2 | ¿Qué datos necesita del cliente y de la moto? |
| P3 | ¿Qué pasa con una moto desde que llega hasta que se va? |
| P4 | ¿Quiénes trabajan en el taller? |
| P5 | ¿Qué se le cobra al cliente? |
| P6 | ¿Qué es lo que más le preguntan los clientes? |
| P7 | ¿Le sirve ver lo que se le ha hecho antes a una moto? |
| P8 | ¿Qué información necesita al final del día? |
| P9 | ¿Todos pueden hacer todo en el sistema? |
| P10 | ¿En qué computador lo van a usar? |
| P11 | ¿Hay algo que le preocupe del sistema? |
| P12 | Si tuviera que escoger, ¿qué necesita primero? |

### Funcionalidades

| ID | Funcionalidad | Qué pidió Don Hernán | Usuario | Fuente | Orden según Don Hernán (P12) |
|---|---|---|---|---|---|
| F1 | Registro de clientes | Guardar nombre, cédula y celular del cliente | Laura | P1, P2, P9 | Lo necesita primero |
| F2 | Registro de motos | Guardar placa, marca, modelo y kilometraje con el que llega, asociada a su cliente | Laura | P1, P2, P9 | Lo necesita primero |
| F3 | Apertura de órdenes de servicio | Abrir una orden para la moto que llega, con lo que le pasa | Laura | P1, P9, P12 | Lo necesita primero |
| F4 | Estados de la moto | Que cada moto pase por Recibida, Diagnóstico, Reparación, Lista y Entregada | Mecánicos | P3, P9 | Lo necesita primero (para saber en qué estado va) |
| F5 | Consulta de estado por placa | Buscar por placa y decirle al cliente en qué estado está su moto | Laura | P6, P12 | Lo necesita primero |
| F6 | Asignación de mecánico | Asignar cada moto a uno de los tres mecánicos | Laura | P4, P9 | No lo menciona en P12 |
| F7 | Repuestos, mano de obra y total | Agregar a la orden los repuestos usados (cantidad y precio) y la mano de obra, y que el sistema calcule el total | Don Hernán | P5, P9 | Puede esperar |
| F8 | Historial por placa | Ver todas las veces que ha venido una moto y qué se le hizo | Don Hernán | P7 | Puede esperar |
| F9 | Reporte del día | Cuántas motos entraron, cuántas se entregaron y cuánto se facturó | Don Hernán | P8, P9 | Puede esperar |
| F10 | Motos demoradas | Saber qué motos llevan más de tres días en el taller sin estar listas | Don Hernán | P8, P9 | Puede esperar |
| F11 | Permisos por rol | Laura registra; los mecánicos solo cambian el estado de sus motos; la plata y los reportes solo los ve Don Hernán | Todos | P9 | No lo menciona en P12 |

### Condiciones del cliente (requisitos no funcionales)

Estas condiciones no son funcionalidades aparte: se incluyen como criterios de aceptación en las historias de usuario que correspondan.

| ID | Condición | Fuente |
|---|---|---|
| C1 | Funcionar sin conexión a internet | P10 |
| C2 | No perder la información si se cierra el programa | P10 |
| C3 | Ser fácil de usar y con mensajes claros | P11 |
| C4 | Validar la placa: formato colombiano de tres letras, dos números y una letra (ABC12D) y sin placas repetidas | P11 |

## Product Backlog

### Épicas

Las épicas agrupan las funcionalidades de la entrevista. La prioridad de cada épica la marca su historia más importante; dentro de una misma épica puede haber historias de distinta prioridad.

| ID | Épica | Funcionalidades | Prioridad |
|---|---|---|---|
| E01 | Registro de clientes y motos | F1, F2 | Alta |
| E02 | Órdenes de servicio y seguimiento | F3, F4, F6 | Alta |
| E03 | Consulta por placa e historial | F5, F8 | Alta |
| E04 | Cobro de la orden | F7 | Media |
| E05 | Reportes del día | F9, F10 | Media |
| E06 | Control de acceso por rol | F11 | Media |

Las condiciones C1 a C4 (sin internet, no perder la información, mensajes claros y validación de la placa) son transversales: aparecen como criterios de aceptación en las historias de todas las épicas que correspondan.

#### E01 — Registro de clientes y motos
Reúne lo necesario para que Laura registre en el mostrador al cliente (nombre, cédula y celular) y su moto (placa, marca, modelo y kilometraje de llegada), validando que la placa tenga el formato colombiano y no esté repetida. Es la base del sistema: sin cliente y moto registrados no se puede abrir una orden. Aporta valor porque los datos dejan de depender de hojas que se mojan, se pierden o no se entienden.
*Fuente: P1, P2, P9, P11.*

#### E02 — Órdenes de servicio y seguimiento
Comprende la apertura de la orden de servicio con lo que le pasa a la moto, la asignación de uno de los tres mecánicos y el avance de la moto por sus estados: Recibida, Diagnóstico, Reparación, Lista y Entregada. Su objetivo es que en todo momento se sepa en qué va cada moto y quién la tiene. Aporta valor porque hoy nadie sabe con certeza qué mecánico tiene cada moto.
*Fuente: P1, P3, P4, P9, P12.*

#### E03 — Consulta por placa e historial
Agrupa la búsqueda por placa para responder "¿ya está mi moto?" y la consulta de todas las veces que una moto ha venido al taller y qué se le hizo. Su objetivo es que Laura responda al instante y que Don Hernán conozca el pasado de cada moto, por ejemplo el último cambio de aceite. Aporta valor porque reduce las llamadas de los clientes y evita repetir trabajos.
*Fuente: P6, P7, P12.*

#### E04 — Cobro de la orden
Reúne el registro en cada orden de los repuestos usados (cantidad y precio) y de la mano de obra, y el cálculo automático del total a cobrar. Su objetivo es que el valor de cada orden sea claro y no dependa de sumas a mano. Aporta valor porque es la base de lo facturado en el día.
*Fuente: P5, P9.*

#### E05 — Reportes del día
Comprende el reporte de cuántas motos entraron, cuántas se entregaron y cuánto se facturó, y la lista de motos que llevan más de tres días en el taller sin estar listas. Su objetivo es que Don Hernán cierre el día sabiendo cómo le fue y qué trabajos se están demorando. Aporta valor porque hoy esa información es difícil de sacar del cuaderno.
*Fuente: P8, P9.*

#### E06 — Control de acceso por rol
Agrupa lo necesario para que cada persona haga solo lo que le corresponde: Laura registra clientes, motos y órdenes; cada mecánico cambia únicamente el estado de las motos que tiene asignadas; la plata y los reportes solo los ve Don Hernán. Al entrar al programa se elige el rol, sin usuarios ni contraseñas. Aporta valor porque protege la información del dinero y evita cambios por error.
*Fuente: P9, P11.*

### Historias de usuario priorizadas

**Resumen:** 6 épicas · 13 historias de usuario · 5 de prioridad alta · 34 puntos estimados por el equipo.

La prioridad sigue lo que Don Hernán dijo que necesita primero (P12): dejar el cuaderno registrando al cliente con su moto, abrir la orden y saber en qué estado va buscando por placa. Dentro de la misma prioridad, el orden lo dan las dependencias.

| # | Código | Historia | Épica | Prioridad | Puntos | Depende de |
|---|---|---|---|---|---|---|
| 1 | HU-REG-01 | Registrar cliente | E01 | Alta | 5 | — |
| 2 | HU-REG-02 | Registrar moto con placa válida | E01 | Alta | 3 | HU-REG-01 |
| 3 | HU-ORD-01 | Abrir orden de servicio | E02 | Alta | 3 | HU-REG-02 |
| 4 | HU-ORD-02 | Cambiar el estado de la moto | E02 | Alta | 2 | HU-ORD-01 |
| 5 | HU-CON-01 | Consultar estado por placa | E03 | Alta | 2 | HU-ORD-01, HU-ORD-02 |
| 6 | HU-ORD-03 | Asignar mecánico a la orden | E02 | Media | 2 | HU-ORD-01 |
| 7 | HU-ACC-01 | Elegir rol al entrar | E06 | Media | 3 | — |
| 8 | HU-ACC-02 | Cada mecánico cambia solo sus motos | E06 | Media | 2 | HU-ACC-01, HU-ORD-02, HU-ORD-03 |
| 9 | HU-COB-01 | Registrar repuestos y mano de obra con total | E04 | Media | 3 | HU-ORD-01 |
| 10 | HU-REP-01 | Reporte del día | E05 | Media | 3 | HU-ORD-02, HU-COB-01 |
| 11 | HU-CON-02 | Historial por placa | E03 | Media | 2 | HU-ORD-01, HU-COB-01 |
| 12 | HU-ACC-03 | La plata y los reportes solo los ve Don Hernán | E06 | Media | 2 | HU-ACC-01, HU-COB-01, HU-REP-01 |
| 13 | HU-REP-02 | Motos demoradas más de tres días | E05 | Baja | 2 | HU-ORD-01, HU-ORD-02 |

Las etiquetas **[C1] a [C4]** marcan los criterios que cubren las condiciones de Don Hernán: [C1] sin internet, [C2] no perder la información, [C3] mensajes claros y [C4] validar la placa.

---

#### E01 — Registro de clientes y motos

##### 1. HU-REG-01 · Registrar cliente
**Como** Laura, **quiero** registrar al cliente con su nombre, cédula y celular, **para** tener sus datos guardados y no depender de las hojas del cuaderno.

*Fuente: P1, P2, P9 · Prioridad: Alta · Puntos: 5 · Depende de: —*

Criterios de aceptación:
- **Dado** que Laura ingresa nombre, cédula y celular, **cuando** confirma el registro, **entonces** el cliente queda guardado y se muestra un mensaje de confirmación con su nombre. [C3]
- **Dado** un campo vacío, o una cédula o celular con caracteres que no son números, **cuando** confirma, **entonces** el cliente no se guarda y el mensaje dice exactamente qué dato corregir. [C3]
- **Dada** una cédula que ya está registrada, **cuando** se intenta registrar de nuevo, **entonces** el sistema avisa que el cliente ya existe y no lo duplica. [C3]
- **Dado** el computador sin conexión a internet, **cuando** Laura registra un cliente, **entonces** el registro funciona normalmente. [C1]
- **Dado** un cliente registrado, **cuando** se cierra el programa y se vuelve a abrir, **entonces** el cliente sigue guardado en el archivo de datos. [C2]

##### 2. HU-REG-02 · Registrar moto con placa válida
**Como** Laura, **quiero** registrar la moto con su placa, marca, modelo y el kilometraje con el que llega, asociada a su cliente, **para** tener identificada cada moto que entra al taller.

*Fuente: P1, P2, P9, P11 · Prioridad: Alta · Puntos: 3 · Depende de: HU-REG-01*

Criterios de aceptación:
- **Dado** un cliente registrado, **cuando** Laura ingresa placa, marca, modelo y kilometraje, **entonces** la moto queda guardada y asociada a ese cliente.
- **Dada** una placa que no tiene tres letras, dos números y una letra, **cuando** se intenta registrar, **entonces** se rechaza con un mensaje que muestra el formato correcto, por ejemplo ABC12D. [C4] [C3]
- **Dada** una placa que ya está registrada, **cuando** se intenta registrar otra vez, **entonces** no se guarda y se avisa que esa placa ya existe. [C4] [C3]
- **Dada** una placa escrita en minúsculas, por ejemplo abc12d, **cuando** se registra, **entonces** se acepta y se guarda en mayúsculas. [C4]
- **Dado** un kilometraje con letras o negativo, o una cédula de cliente que no existe, **cuando** se confirma, **entonces** no se guarda y el mensaje indica qué corregir. [C3]
- **Dada** una moto registrada, **cuando** se cierra y se vuelve a abrir el programa, **entonces** la moto sigue guardada. [C2]

---

#### E02 — Órdenes de servicio y seguimiento

##### 3. HU-ORD-01 · Abrir orden de servicio
**Como** Laura, **quiero** abrir una orden de servicio para una moto registrada, anotando lo que le pasa, **para** que el trabajo quede registrado desde que la moto llega.

*Fuente: P1, P3, P9, P12 · Prioridad: Alta · Puntos: 3 · Depende de: HU-REG-02*

Criterios de aceptación:
- **Dada** una placa registrada, **cuando** Laura abre una orden y escribe lo que le pasa a la moto, **entonces** la orden se crea con un número, la fecha de ingreso y el estado Recibida.
- **Dada** una placa que no está registrada, **cuando** se intenta abrir una orden, **entonces** no se abre y el mensaje indica que primero hay que registrar la moto. [C3]
- **Dada** una moto que ya tiene una orden sin entregar, **cuando** se intenta abrir otra, **entonces** el sistema avisa que esa moto ya está en el taller y no crea una segunda orden. [C3]
- **Dada** una moto que ya se entregó y vuelve al taller, **cuando** Laura abre una nueva orden, **entonces** se crea sin tener que registrar la moto otra vez.
- **Dada** una orden abierta, **cuando** se cierra y se vuelve a abrir el programa, **entonces** la orden sigue guardada con sus datos. [C2]

##### 4. HU-ORD-02 · Cambiar el estado de la moto
**Como** mecánico, **quiero** pasar la moto al siguiente estado (Diagnóstico, Reparación, Lista y Entregada), **para** que en el taller se sepa en qué va cada moto.

*Fuente: P3, P9 · Prioridad: Alta · Puntos: 2 · Depende de: HU-ORD-01*

Criterios de aceptación:
- **Dada** una orden en un estado, **cuando** el mecánico la avanza, **entonces** pasa al siguiente estado en este orden: Recibida → Diagnóstico → Reparación → Lista → Entregada.
- **Dada** una orden, **cuando** el mecánico va a cambiar el estado, **entonces** el sistema muestra el estado actual y el siguiente, sin que tenga que escribir el nombre del estado. [C3]
- **Dado** un cambio de estado, **cuando** se confirma, **entonces** se muestra un mensaje como «La moto ABC12D pasó a Reparación». [C3]
- **Dada** una orden que pasa a Entregada, **cuando** se confirma, **entonces** se guarda la fecha de entrega y la orden ya no admite más cambios de estado.
- **Dado** un cambio de estado, **cuando** se cierra y se vuelve a abrir el programa, **entonces** el estado nuevo se conserva. [C2]

*Nota: la restricción de que cada mecánico cambie solo sus motos se agrega con HU-ACC-02.*

##### 6. HU-ORD-03 · Asignar mecánico a la orden
**Como** Laura, **quiero** asignar cada moto a uno de los tres mecánicos al abrir la orden, **para** que se sepa con certeza quién la tiene.

*Fuente: P4, P9 · Prioridad: Media · Puntos: 2 · Depende de: HU-ORD-01*

Criterios de aceptación:
- **Dada** una orden nueva, **cuando** Laura elige un mecánico de la lista de los tres del taller, **entonces** la orden queda asignada a ese mecánico.
- **Dada** una opción que no está en la lista, **cuando** se intenta asignar, **entonces** se rechaza y se vuelve a mostrar la lista. [C3]
- **Dada** una orden asignada, **cuando** se consulta, **entonces** muestra el nombre del mecánico.
- **Dada** una orden asignada, **cuando** se cierra y se vuelve a abrir el programa, **entonces** la asignación se conserva. [C2]

---

#### E03 — Consulta por placa e historial

##### 5. HU-CON-01 · Consultar estado por placa
**Como** Laura, **quiero** buscar una moto por su placa y ver en qué estado está, **para** responderle al cliente de inmediato cuando pregunta «¿ya está mi moto?».

*Fuente: P6, P12 · Prioridad: Alta · Puntos: 2 · Depende de: HU-ORD-01, HU-ORD-02*

Criterios de aceptación:
- **Dada** una placa con una orden en curso, **cuando** Laura la busca, **entonces** el sistema muestra el estado actual, la fecha de ingreso y lo que le pasaba a la moto.
- **Dada** una placa que no está registrada, **cuando** se busca, **entonces** se muestra un mensaje como «No hay ninguna moto con la placa ABC12D». [C3]
- **Dada** una placa registrada sin orden en curso, **cuando** se busca, **entonces** el sistema indica que la moto no está en el taller. [C3]
- **Dada** una placa escrita en minúsculas, **cuando** se busca, **entonces** se encuentra igual que si estuviera en mayúsculas. [C4]
- **Dado** el computador sin conexión a internet, **cuando** se hace la consulta, **entonces** funciona normalmente. [C1]

##### 11. HU-CON-02 · Historial por placa
**Como** Don Hernán, **quiero** ver todas las veces que ha venido una moto y qué se le hizo, **para** saber, por ejemplo, cuándo fue su último cambio de aceite.

*Fuente: P7 · Prioridad: Media · Puntos: 2 · Depende de: HU-ORD-01, HU-COB-01*

Criterios de aceptación:
- **Dada** una placa con varias órdenes, **cuando** Don Hernán consulta su historial, **entonces** se listan todas, de la más reciente a la más antigua, con la fecha, lo que le pasaba, el mecánico, el estado, los repuestos usados y el total.
- **Dada** una placa sin órdenes, **cuando** se consulta, **entonces** se muestra un mensaje claro de que no tiene historial. [C3]
- **Dada** una placa que no está registrada, **cuando** se consulta, **entonces** el mensaje lo indica. [C3]

---

#### E04 — Cobro de la orden

##### 9. HU-COB-01 · Registrar repuestos y mano de obra con total
**Como** Don Hernán, **quiero** agregar a la orden los repuestos usados, con su cantidad y precio, y el valor de la mano de obra, **para** que el sistema calcule el total a cobrar sin hacer sumas a mano.

*Fuente: P5, P9 · Prioridad: Media · Puntos: 3 · Depende de: HU-ORD-01*

Criterios de aceptación:
- **Dada** una orden, **cuando** Don Hernán agrega un repuesto con nombre, cantidad y precio unitario, **entonces** el repuesto queda en la orden con su subtotal (cantidad × precio).
- **Dada** una orden, **cuando** registra el valor de la mano de obra, **entonces** queda guardado en la orden.
- **Dada** una orden con repuestos y mano de obra, **cuando** se consulta, **entonces** muestra el total = suma de los subtotales de los repuestos + mano de obra.
- **Dada** una cantidad o un precio con letras, en cero o negativo, **cuando** se ingresa, **entonces** se rechaza con un mensaje claro. [C3]
- **Dada** una orden con repuestos, **cuando** se cierra y se vuelve a abrir el programa, **entonces** los repuestos y el total se conservan. [C2]

---

#### E05 — Reportes del día

##### 10. HU-REP-01 · Reporte del día
**Como** Don Hernán, **quiero** ver al final del día cuántas motos entraron, cuántas se entregaron y cuánto se facturó, **para** saber cómo le fue al taller ese día.

*Fuente: P8, P9 · Prioridad: Media · Puntos: 3 · Depende de: HU-ORD-02, HU-COB-01*

Criterios de aceptación:
- **Dado** el día actual, **cuando** Don Hernán pide el reporte, **entonces** se muestra la cantidad de órdenes con fecha de ingreso de ese día y la cantidad de órdenes entregadas ese día.
- **Dado** el mismo reporte, **cuando** se calcula lo facturado, **entonces** es la suma de los totales de las órdenes entregadas ese día.
- **Dado** un día sin movimiento, **cuando** se pide el reporte, **entonces** se muestran los valores en cero, sin errores. [C3]

##### 13. HU-REP-02 · Motos demoradas más de tres días
**Como** Don Hernán, **quiero** ver qué motos llevan más de tres días en el taller sin estar listas, **para** saber qué trabajos se están demorando.

*Fuente: P8 · Prioridad: Baja · Puntos: 2 · Depende de: HU-ORD-01, HU-ORD-02*

Criterios de aceptación:
- **Dadas** órdenes en estado Recibida, Diagnóstico o Reparación con más de tres días desde su fecha de ingreso, **cuando** Don Hernán consulta las motos demoradas, **entonces** se listan con placa, días en el taller, estado y mecánico.
- **Dadas** órdenes en estado Lista o Entregada, **cuando** se hace la consulta, **entonces** no aparecen en la lista.
- **Dado** que ninguna moto pasa de tres días, **cuando** se consulta, **entonces** se muestra el mensaje «No hay motos demoradas». [C3]

---

#### E06 — Control de acceso por rol

##### 7. HU-ACC-01 · Elegir rol al entrar
**Como** trabajador del taller, **quiero** elegir mi rol al abrir el programa, **para** ver solo las opciones que me corresponden.

*Fuente: P9, P11 · Prioridad: Media · Puntos: 3 · Depende de: —*

Criterios de aceptación:
- **Dado** que se abre el programa, **cuando** aparece el menú inicial, **entonces** se puede elegir entre Laura (mostrador), Mecánico y Don Hernán.
- **Dado** que se elige Mecánico, **cuando** se continúa, **entonces** el sistema pide escoger el nombre del mecánico de la lista de los tres.
- **Dado** un rol elegido, **cuando** se muestra el menú, **entonces** solo aparecen las opciones de ese rol.
- **Dada** una opción que no existe, **cuando** se elige, **entonces** se muestra un mensaje claro y se vuelve a preguntar. [C3]

##### 8. HU-ACC-02 · Cada mecánico cambia solo sus motos
**Como** Don Hernán, **quiero** que cada mecánico solo pueda cambiar el estado de las motos que tiene asignadas, **para** evitar cambios por error en motos de otros.

*Fuente: P9 · Prioridad: Media · Puntos: 2 · Depende de: HU-ACC-01, HU-ORD-02, HU-ORD-03*

Criterios de aceptación:
- **Dado** un mecánico que entra al sistema, **cuando** ve sus motos, **entonces** solo aparecen las órdenes asignadas a él.
- **Dado** un mecánico que intenta cambiar el estado de una moto asignada a otro, **cuando** lo intenta, **entonces** no se permite y el mensaje lo explica. [C3]
- **Dado** el rol de Laura o de Don Hernán, **cuando** se muestra el menú, **entonces** no aparece la opción de cambiar estados.

##### 12. HU-ACC-03 · La plata y los reportes solo los ve Don Hernán
**Como** Don Hernán, **quiero** que la información del dinero y los reportes solo los pueda ver yo, **para** proteger la información de la plata del taller.

*Fuente: P9 · Prioridad: Media · Puntos: 2 · Depende de: HU-ACC-01, HU-COB-01, HU-REP-01*

Criterios de aceptación:
- **Dado** el rol de Laura o de un mecánico, **cuando** se muestra el menú, **entonces** no aparecen las opciones de repuestos y mano de obra, historial ni reportes.
- **Dado** el rol de Laura, **cuando** consulta el estado por placa, **entonces** no se muestran valores en dinero.
- **Dado** el rol de Don Hernán, **cuando** se muestra el menú, **entonces** aparecen todas las opciones de dinero y reportes.

---

### Definición de Listo (DoR)

Una historia puede entrar a un sprint cuando:
- Está escrita en el formato «Como… quiero… para…» y cita la pregunta de la entrevista de donde sale.
- Tiene criterios de aceptación en formato Dado / Cuando / Entonces.
- Fue estimada en puntos por el equipo.
- Sus dependencias están terminadas o entran en el mismo sprint.
- Es lo bastante pequeña para terminarse dentro del sprint.

### Definición de Terminado (DoD)

Una historia está terminada cuando:
- Cumple **todos** sus criterios de aceptación (si falta uno, no está terminada y vuelve al backlog).
- El código está en la rama `main` del repositorio y el programa corre con `python main.py`.
- Funciona sin conexión a internet y guarda la información en el archivo JSON.
- Los mensajes al usuario están en español y son claros.
- Se probaron sus criterios de aceptación y el resultado quedó registrado.
- Se demostró en la Sprint Review y el Product Owner la aceptó.

## Sprint 1

### Sprint Planning

- **Fecha:** 14 de diciembre de 2026, 8:09 p. m.
- **Duración del sprint:** del 14 al 16 de diciembre de 2026.
- **Objetivo del Sprint:** dejar el cuaderno. Laura puede registrar al cliente con su moto y abrir la orden, el mecánico actualiza el estado y cualquiera puede consultar por la placa en qué va la moto, sin perder la información al cerrar el programa.

**Historias comprometidas** (todas de prioridad alta):

| Historia | Prioridad | Puntos |
|---|---|---|
| HU-REG-01 · Registrar cliente | Alta | 5 |
| HU-REG-02 · Registrar moto con placa válida | Alta | 3 |
| HU-ORD-01 · Abrir orden de servicio | Alta | 3 |
| HU-ORD-02 · Cambiar el estado de la moto | Alta | 2 |
| HU-CON-01 · Consultar estado por placa | Alta | 2 |
| **Total comprometido** | | **15** |

### Sprint Backlog

| Código | Tarea | Responsable | Estado |
|---|---|---|---|
| **HU-REG-01** | **Registrar cliente** | | |
| HU-REG-01.01 | Crear la estructura del programa: `main.py` con el menú principal | Jeyson Vargas | Hecho |
| HU-REG-01.02 | Guardar y cargar la información en `datos.json` (al abrir el programa y después de cada cambio) | Cristian Daniel Díaz | Hecho |
| HU-REG-01.03 | Registrar cliente con validaciones (campos vacíos, solo números, cédula repetida) y mensajes claros | Jeyson Vargas | Hecho |
| HU-REG-01.04 | Probar los criterios de aceptación de HU-REG-01 y registrar el resultado | Santiago Cifuentes | Hecho |
| **HU-REG-02** | **Registrar moto con placa válida** | | |
| HU-REG-02.01 | Validar la placa: formato ABC12D, convertir a mayúsculas y rechazar repetidas | Cristian Daniel Díaz | Hecho |
| HU-REG-02.02 | Registrar la moto asociada a la cédula del cliente, con kilometraje validado | Jeyson Vargas | Hecho |
| HU-REG-02.03 | Probar los criterios de aceptación de HU-REG-02 y registrar el resultado | Santiago Cifuentes | Hecho |
| **HU-ORD-01** | **Abrir orden de servicio** | | |
| HU-ORD-01.01 | Abrir la orden con número, fecha de ingreso, lo que le pasa a la moto y estado Recibida | Jeyson Vargas | Hecho |
| HU-ORD-01.02 | Validar placa no registrada y orden ya abierta; permitir nueva orden si la moto ya se entregó | Jeyson Vargas | Hecho |
| HU-ORD-01.03 | Probar los criterios de aceptación de HU-ORD-01 y registrar el resultado | Santiago Cifuentes | Hecho |
| **HU-ORD-02** | **Cambiar el estado de la moto** | | |
| HU-ORD-02.01 | Avanzar al siguiente estado mostrando el actual y el siguiente; guardar fecha de entrega y bloquear Entregada | Jeyson Vargas | Hecho |
| HU-ORD-02.02 | Probar los criterios de aceptación de HU-ORD-02 y registrar el resultado | Santiago Cifuentes | Hecho |
| **HU-CON-01** | **Consultar estado por placa** | | |
| HU-CON-01.01 | Buscar por placa y mostrar estado, fecha de ingreso y lo que le pasa; mensajes de placa no registrada o moto fuera del taller | Cristian Daniel Díaz | Hecho |
| HU-CON-01.02 | Probar los criterios de aceptación de HU-CON-01 y registrar el resultado | Santiago Cifuentes | Hecho |
### Reuniones y Daily Stand ups
#### Reunión 1 — Socialización del proyecto, roles y asignación de tareas
- **Fecha:** [14 de diciembre de 2026]
- **Participantes:** Santiago Cifuentes (Product Owner), Cristian Daniel Díaz (Scrum Master), Jeyson Vargas (Equipo de desarrollo)
- **Resumen de lo tratado:**
  - Socialización del proyecto **MotoRápido** y del contexto del taller de Don Hernán.
  - Definición y confirmación de roles SCRUM dentro del equipo.
  - Revisión y asignación de las tareas iniciales del Sprint Backlog para avanzar en el desarrollo y las pruebas.
- **Evidencia:**
![Inicio reunión 1](evidence_Scrum/reunion_1/Inicio.jpeg)
![Desarrollo reunión 1](evidence_Scrum/reunion_1/Desarrollo.jpeg)
![Final reunión 1](evidence_Scrum/reunion_1/Final.jpeg)

#### Reunión 2 — Seguimiento de las tareas asignadas
**Fecha:** 15 de diciembre de 2026
- **Participantes:** Santiago Cifuentes (Product Owner), Cristian Daniel Díaz (Scrum Master), Jeyson Vargas (Equipo de desarrollo)
- **Resumen de lo tratado:**
  - Seguimiento al avance de las tareas asignadas en el Sprint Backlog del proyecto **MotoRápido**.
  - Socialización de los avances individuales y resolución de dudas relacionadas con el desarrollo de las funcionalidades.
  - Definición de criterios técnicos comunes para garantizar la coherencia entre las funciones, las estructuras de datos y los diferentes módulos del código.
  - Establecimiento de acuerdos sobre la implementación e integración de las funcionalidades asignadas a cada integrante, con el propósito de evitar incompatibilidades y facilitar el trabajo colaborativo.
- **Evidencia:**
![Inicio reunión 2](evidence_Scrum/reunion_2/Inicio_2.jpeg)
![Desarrollo reunión 2](evidence_Scrum/reunion_2/Desarrollo_2.jpeg)
![Final reunión 2](evidence_Scrum/reunion_2/Final_2.jpeg)

#### Reunión 3 — Finalización y revisión del proyecto
- **Fecha:** 16 de diciembre de 2026
- **Participantes:** Santiago Cifuentes (Product Owner), Cristian Daniel Díaz (Scrum Master), Jeyson Vargas (Equipo de desarrollo)
- **Resumen de lo tratado:**
  - Socialización de los resultados y avances finales de las tareas asignadas en el Sprint Backlog del proyecto **MotoRápido**.
  - Identificación y socialización de los inconvenientes técnicos y las dificultades presentadas durante el desarrollo del proyecto, así como de las soluciones implementadas por los integrantes del equipo.
  - Revisión de la integración de las funcionalidades desarrolladas, con el propósito de garantizar la coherencia y el correcto funcionamiento de los diferentes módulos del código.
  - Coordinación y finalización de los últimos detalles del proyecto, verificando el cumplimiento de los requerimientos establecidos.
- **Evidencia:**
![Inicio reunión 3](evidence_Scrum/reunion_3/Inicio_3.jpeg)
![Desarrollo reunión 3](evidence_Scrum/reunion_3/Desarrollo_3.jpeg)
![Final reunión 3](evidence_Scrum/reunion_3/Final_3.jpeg)

### Evidencias del tablero Kanban (Sprint 1)

- **Inicio del Sprint 1:**
  ![Kanban inicio Sprint 1](evidence_Scrum/Kanban/VIEW%201.jpeg)
- **Mitad del Sprint 1:**
  ![Kanban mitad Sprint 1](evidence_Scrum/Kanban/VIEW_2.png)
- **Final del Sprint 1:**
  ![Kanban final Sprint 1](evidence_Scrum/Kanban/VIEW_3.jpeg)

### Registro de pruebas de aceptación (Sprint 1)

Responsable: Santiago Cifuentes (Product Owner). Cada criterio de aceptación se probó a mano ejecutando `python main.py`, empezando con el archivo de datos vacío (`{"clientes": [], "motos": [], "ordenes": []}`).

**Datos de prueba**
- Cliente: Ana Pérez · cédula 1012345678 · celular 3001112233
- Moto: placa ABC12D · Yamaha · FZ 2.0 · 12000 km

**Fecha de las pruebas:** 16 y 17 de diciembre de 2026 · **Última versión probada:** commit `55c8759`

#### HU-REG-01 · Registrar cliente

| # | Criterio | Cómo se probó | Resultado |
|---|---|---|---|
| 1 | Registro con mensaje de confirmación | Registrar a Ana Pérez con datos válidos | ✅ Cumple: «Cliente Ana Pérez registrado con exito.» |
| 2 | Campo vacío o cédula/celular con letras: no se guarda y el mensaje dice qué corregir | Dejar el nombre vacío · cédula `10A22` · celular `30O1` | ✅ Cumple: «debes llenar el campo de nombre» / «de cedula» / «de celular» según el dato que falte · «la cedula solo debe tener numeros» · «el celular solo debe tener numeros» |
| 3 | Cédula repetida: avisa y no duplica | Registrar otra vez la cédula 1012345678 | ✅ Cumple: «ya existe un cliente registrado con esta cedula» |
| 4 | Funciona sin internet [C1] | Registrar con el wifi apagado | ✅ Cumple: el programa solo usa `json` y archivos locales |
| 5 | El cliente sigue guardado al cerrar y abrir [C2] | Registrar, salir con 0, volver a abrir y revisar `datos.json` | ✅ Cumple |

Resultado: 5 de 5 criterios cumplen. En las primeras pruebas (commits `ff5c49d` y `55d6097`) fallaba el criterio 2: la cédula con letras se guardaba y el mensaje de campo vacío no decía cuál faltaba. Se corrigió en los commits `22f8ac3` y `851045d`.

Observación: si `datos.json` no existe, el programa se cierra con un error de Python al abrirlo.

#### HU-REG-02 · Registrar moto con placa válida

| # | Criterio | Cómo se probó | Resultado |
|---|---|---|---|
| 1 | La moto queda guardada y asociada al cliente | Registrar ABC12D con la cédula 1012345678 | ✅ Cumple: «Moto ABC12D registrada correctamente.» y queda con `cedula_cliente` 1012345678 |
| 2 | Placa con formato inválido se rechaza mostrando el formato ABC12D [C4] [C3] | Placas `AB123D`, `ABC123`, `1BC12D` | ✅ Cumple: «la placa debe tener el formato ABC12D (3 letras, 2 números y 1 letra en mayúsculas)» |
| 3 | Placa repetida no se guarda [C4] [C3] | Registrar ABC12D por segunda vez | ✅ Cumple: «ya existe una moto registrada con esa placa» |
| 4 | Placa en minúsculas se guarda en mayúsculas [C4] | Registrar `xyz34e` | ✅ Cumple: se guardó `XYZ34E` |
| 5 | Kilometraje con letras o negativo, o cédula inexistente: no se guarda [C3] | Kilometraje `12a00` y `-5` · cédula 999 | ✅ Cumple: «el kilometraje debe ser un número entero positivo» · «no existe un cliente con esa cédula. Registra primero al cliente» |
| 6 | La moto sigue guardada al cerrar y abrir [C2] | Registrar, salir con 0, volver a abrir y revisar `datos.json` | ✅ Cumple |

Resultado: 6 de 6 criterios cumplen.

#### HU-ORD-01 · Abrir orden de servicio

| # | Criterio | Cómo se probó | Resultado |
|---|---|---|---|
| 1 | Orden con número, fecha de ingreso y estado Recibida | Abrir orden para ABC12D: «No prende» | ✅ Cumple: «Orden #1 creada para la moto ABC12D (Estado: Recibida, Fecha: …)» |
| 2 | Placa no registrada: no se abre y pide registrar la moto [C3] | Abrir orden para `ZZZ99Z` | ✅ Cumple: «esa placa no está registrada. Primero hay que registrar la moto» |
| 3 | Moto con orden sin entregar: no crea otra [C3] | Abrir una segunda orden para ABC12D | ✅ Cumple: «esa moto ya está en el taller con una orden abierta» |
| 4 | Moto ya entregada: se abre nueva orden sin registrarla otra vez | Llevar la orden a Entregada y abrir otra con `abc12d` | ✅ Cumple: se creó la orden #2 |
| 5 | La orden sigue guardada al cerrar y abrir [C2] | Abrir orden, salir con 0, volver a abrir y revisar `datos.json` | ✅ Cumple |

Resultado: 5 de 5 criterios cumplen.

#### HU-ORD-02 · Cambiar el estado de la moto

| # | Criterio | Cómo se probó | Resultado |
|---|---|---|---|
| 1 | Avanza en orden: Recibida → Diagnóstico → Reparación → Lista → Entregada | Avanzar la orden de ABC12D cuatro veces | ✅ Cumple |
| 2 | Muestra el estado actual y el siguiente, sin escribirlos [C3] | Revisar la pantalla antes de confirmar | ✅ Cumple: «Estado actual: Recibida \| Siguiente estado: Diagnóstico» y se confirma con s/n |
| 3 | Mensaje «La moto ABC12D pasó a …» [C3] | Revisar el mensaje después de cada cambio | ✅ Cumple: «La moto ABC12D pasó a Diagnóstico.» |
| 4 | En Entregada guarda la fecha de entrega y no admite más cambios | Intentar avanzar una orden entregada | ✅ Cumple: guarda `fecha_entrega` y responde «la moto ABC12D no tiene una orden abierta» |
| 5 | El estado se conserva al cerrar y abrir [C2] | Cambiar estado, salir y volver a abrir | ✅ Cumple |

Resultado: 5 de 5 criterios cumplen.

#### HU-CON-01 · Consultar estado por placa

| # | Criterio | Cómo se probó | Resultado |
|---|---|---|---|
| 1 | Muestra estado, fecha de ingreso y lo que le pasa | Consultar ABC12D con orden en curso | ✅ Cumple: muestra el número de orden, «Estado: Diagnóstico», la fecha de ingreso y «Lo que le pasa: No prende» |
| 2 | Placa no registrada: «No hay ninguna moto con la placa …» [C3] | Consultar `ZZZ99Z` | ✅ Cumple: «No hay ninguna moto con la placa ZZZ99Z.» |
| 3 | Moto sin orden en curso: indica que no está en el taller [C3] | Consultar una moto ya entregada y una sin orden | ✅ Cumple: «La moto ABC12D no está en el taller: no tiene una orden en curso.» |
| 4 | Placa en minúsculas se encuentra igual [C4] | Consultar `abc12d` | ✅ Cumple |
| 5 | Funciona sin internet [C1] | Consultar con el wifi apagado | ✅ Cumple: el programa solo usa `json`, `re`, `datetime` y archivos locales |

Resultado: 5 de 5 criterios cumplen.

### Sprint Review

- **Fecha:** 17 de diciembre de 2026.
- **Participantes:** Santiago Cifuentes (Product Owner), Cristian Daniel Díaz (Scrum Master), Jeyson Vargas (Equipo de desarrollo).
- **Objetivo del Sprint:** dejar el cuaderno. Laura puede registrar al cliente con su moto y abrir la orden, el mecánico actualiza el estado y cualquiera puede consultar por la placa en qué va la moto, sin perder la información al cerrar el programa.
- **Versión revisada:** commit `55c8759`.
- **Demostración:** el equipo de desarrollo muestra el incremento en el video de sustentación, empezando con el archivo de datos vacío: registrar cliente, registrar moto, abrir la orden, consultarla por placa, avanzarla de Recibida a Entregada y cerrar y abrir el programa para comprobar que la información sigue guardada.

**Resultado por historia.** El Product Owner revisó cada criterio de aceptación con el registro de pruebas. Una historia que no cumple todos sus criterios se rechaza y vuelve al Product Backlog.

| Historia | Puntos | Criterios cumplidos | Decisión del PO | Motivo |
|---|---|---|---|---|
| HU-REG-01 · Registrar cliente | 5 | 5 de 5 | ✅ Aceptada | Cumple todos sus criterios: si falta un dato, el mensaje dice cuál, y la cédula y el celular solo aceptan números. |
| HU-REG-02 · Registrar moto con placa válida | 3 | 6 de 6 | ✅ Aceptada | Cumple todos sus criterios, incluida la validación de la placa ABC12D sin repetir [C4]. |
| HU-ORD-01 · Abrir orden de servicio | 3 | 5 de 5 | ✅ Aceptada | Cumple todos sus criterios. |
| HU-ORD-02 · Cambiar el estado de la moto | 2 | 5 de 5 | ✅ Aceptada | Cumple todos sus criterios. |
| HU-CON-01 · Consultar estado por placa | 2 | 5 de 5 | ✅ Aceptada | Cumple todos sus criterios. |
| **Total** | **15** | | **15 puntos aceptados** | 5 de 5 historias aceptadas |

**Observaciones del Product Owner (como Don Hernán):**
- El programa ya reemplaza el cuaderno: Laura registra al cliente y su moto, abre la orden, los mecánicos avanzan el estado y cualquiera responde por la placa en qué va la moto. La información no se pierde al cerrarlo.
- En la primera revisión de pruebas, HU-REG-01 no decía qué dato faltaba y HU-CON-01 no estaba en el menú. Las dos se corrigieron antes de la demostración y se volvieron a probar.
- Al pasar una moto a Lista, el programa ya muestra el celular del cliente. Eso no estaba en el alcance comprometido del Sprint 1, así que no se tuvo en cuenta para aceptar HU-ORD-02.

### Retrospectiva y métricas

*Pendiente.*

## Refinamiento del Product Backlog y Sprint 2

### Solicitud de cambio

Al terminar el Sprint 1, Don Hernán pidió:

> «Muchachos, se me olvidaba: cuando una moto quede lista, quiero ver el número de celular del cliente en pantalla para llamarlo de una vez.»

**Cómo se incorporó.** En el refinamiento del 17 de diciembre de 2026 el Product Owner la convirtió en una historia de usuario nueva de la épica E02 (Órdenes de servicio y seguimiento), porque ocurre cuando la orden pasa al estado Lista. El equipo la estimó en 1 punto y el Product Owner le dio prioridad alta: la pidió el cliente, es pequeña y ahorra llamadas en el taller. No se metió en el Sprint 1 porque llegó cuando ya estaba cerrado; queda para el Sprint 2.

Durante el Sprint 1 el programa alcanzó a mostrar el celular al pasar a Lista, pero sin el nombre del dueño y fuera del alcance comprometido. Por eso no se contó en el Sprint 1 y la historia se planifica completa, con sus criterios, en el Sprint 2.

##### HU-ORD-04 · Ver el celular del cliente cuando la moto queda lista
**Como** Don Hernán, **quiero** que cuando una moto pase al estado Lista aparezca en pantalla el nombre y el celular de su dueño, **para** llamarlo de una vez y que recoja la moto.

*Fuente: solicitud de cambio al cierre del Sprint 1 · Épica: E02 · Prioridad: Alta · Puntos: 1 · Depende de: HU-ORD-02*

Criterios de aceptación:
- **Dada** una orden que pasa a Lista, **cuando** se confirma el cambio de estado, **entonces** se muestra un mensaje como «La moto ABC12D está lista. Llamar a Ana Pérez al 3001112233». [C3]
- **Dado** un cambio a cualquier otro estado, **cuando** se confirma, **entonces** no se muestra el celular, solo el mensaje del nuevo estado.
- **Dado** el computador sin conexión a internet, **cuando** la moto pasa a Lista, **entonces** el celular se muestra normalmente. [C1]

### Product Backlog repriorizado

Las cinco historias del Sprint 1 se aceptaron en la Sprint Review y salen del Product Backlog. La solicitud de cambio entra primero, con prioridad alta, y luego va el resto en el orden que ya tenía.

| # | Código | Historia | Épica | Prioridad | Puntos | Depende de |
|---|---|---|---|---|---|---|
| 1 | HU-ORD-04 | Ver el celular del cliente cuando la moto queda lista (nueva) | E02 | Alta | 1 | HU-ORD-02 |
| 2 | HU-ORD-03 | Asignar mecánico a la orden | E02 | Media | 2 | HU-ORD-01 |
| 3 | HU-ACC-01 | Elegir rol al entrar | E06 | Media | 3 | — |
| 4 | HU-ACC-02 | Cada mecánico cambia solo sus motos | E06 | Media | 2 | HU-ACC-01, HU-ORD-02, HU-ORD-03 |
| 5 | HU-COB-01 | Registrar repuestos y mano de obra con total | E04 | Media | 3 | HU-ORD-01 |
| 6 | HU-REP-01 | Reporte del día | E05 | Media | 3 | HU-ORD-02, HU-COB-01 |
| 7 | HU-CON-02 | Historial por placa | E03 | Media | 2 | HU-ORD-01, HU-COB-01 |
| 8 | HU-ACC-03 | La plata y los reportes solo los ve Don Hernán | E06 | Media | 2 | HU-ACC-01, HU-COB-01, HU-REP-01 |
| 9 | HU-REP-02 | Motos demoradas más de tres días | E05 | Baja | 2 | HU-ORD-01, HU-ORD-02 |

**Resumen:** 9 historias pendientes · 20 puntos. Con la historia nueva, el producto completo tiene 14 historias y 35 puntos, de los que se aceptaron 15 en el Sprint 1.

### Sprint 2 (planificado, no se desarrolla)

- **Capacidad:** 15 puntos, la velocidad del Sprint 1. No se compromete más de lo que el equipo terminó en el Sprint 1.
- **Objetivo del Sprint:** avisar al cliente cuando su moto está lista y organizar el trabajo del taller: cada moto con su mecánico, cada persona con sus permisos y cada orden con su cobro y el reporte del día.

**Historias planificadas** (en orden de prioridad):

| Historia | Prioridad | Puntos |
|---|---|---|
| HU-ORD-04 · Ver el celular del cliente cuando la moto queda lista | Alta | 1 |
| HU-ORD-03 · Asignar mecánico a la orden | Media | 2 |
| HU-ACC-01 · Elegir rol al entrar | Media | 3 |
| HU-ACC-02 · Cada mecánico cambia solo sus motos | Media | 2 |
| HU-COB-01 · Registrar repuestos y mano de obra con total | Media | 3 |
| HU-REP-01 · Reporte del día | Media | 3 |
| **Total** | | **14** |

HU-CON-02 (2 puntos) ya no cabe en la capacidad; queda en el Product Backlog con HU-ACC-03 y HU-REP-02 para el sprint siguiente. Las fechas y las tareas del Sprint 2 se definen en su Sprint Planning.

## Video de presentación del proyecto

En el siguiente video se presenta el proyecto **MotoRápido**, su funcionamiento y las principales funcionalidades desarrolladas para la gestión de clientes, motocicletas y órdenes de servicio del taller.

[Ver video de presentación en YouTube](https://youtu.be/SXVGs2s1wAQ)

[![Video de presentación de MotoRápido](https://img.youtube.com/vi/SXVGs2s1wAQ/0.jpg)](https://youtu.be/SXVGs2s1wAQ)

## Transcripción de la sustentación del proyecto

Como evidencia de la sustentación del proyecto **MotoRápido**, se adjunta la transcripción de la reunión realizada mediante Microsoft Teams el 17 de diciembre de 2026, en la cual se presentó el funcionamiento del sistema y el desarrollo del proyecto bajo la metodología SCRUM.

[Descargar transcripción de la sustentación (.docx)](./documentation/sustentacion_SCRUM_transcripcion.docx)
