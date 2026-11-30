# VALPARAISO MOTORS · Contexto completo para Claude

> **Para Claude:** este archivo resume semanas de trabajo con el dueño de esta cuenta para el contenido de redes de Valparaiso Motors. Leelo entero antes de proponer o producir algo. Las reglas de la sección 2 no se negocian. Todo lo que diga "verificar" hay que confirmarlo antes de publicarlo.
>
> **Para vos (el usuario):**
> - **En claude.ai:** creá un Proyecto "Valparaiso Motors", subí este archivo en "Conocimiento del proyecto" y pegá la sección 0 en "Instrucciones del proyecto". Subí también el logo (PNG negro y PNG blanco) y los dos PDF de guiones.
> - **En Claude Code:** guardá este archivo como `CLAUDE.md` en la carpeta o repositorio del proyecto. Claude lo lee solo al arrancar cada sesión.
>
> Última actualización: 20/11/2026 (los datos del ORA 03 de la sección 3 ahora salen de la ficha técnica oficial, y la sección 6 suma el carrusel «Tu auto se carga como tu celular» del ORA 03, con sus lecciones y su versión animada: 8 videos cortos, interior negro; después, la portada con el auto delante del reloj, y al final la portada-gancho «¿Y si nunca más cargás nafta?» con el auto blanco y los 4 colores que pidió el dueño; el 22/11, la portada con terminación premium, y el 23/11, la portada con el mismo estilo de pantalla de celular que las otras placas y, después, con mucho menos texto). El 30/11, el calendario de contenidos (sección 6), su primer carrusel, «¿Cuál se enchufa y cuál no?», y el faceless D29 «¿Qué pasa si se te acaba la batería en la ruta?». Antes, 19/11/2026 (se sumaron cuatro reels a la sección 6: el de leads «¿Híbrido, eléctrico o enchufable?», con su lección sobre el cierre; el del asesor «3 preguntas antes de firmar», con un personaje serio que el dueño pidió; su versión 2, en la que el asesor explica el Eado Plus con rayos X; y «Ramiro y sus tres miedos», con el personaje en el estilo de la skill y un guion con historia, que el dueño pidió después. La sección 11 dice qué personajes van. Antes, 18/11/2026: se sumaron la sección 10, "De un viral a un sistema", con la plantilla «Elegí un lado»; los datos verificados de la CS55 Plus PHEV; las reglas para guiones de vendedor; y la sección 11, la skill cartoon-3d-short, que se usa como caja de herramientas: el dueño descartó el dibujo animado por informal). Antes, 02/11/2026: las reglas de noviembre (algo cada 0,3 s, fórmula de retención, motion design, subtítulos palabra por palabra y sonido real).

### En este repositorio
- **Logo** (PNG con fondo transparente, solo letras, sin caja), en `valparaiso-motors/logo/`:
  - `valparaiso-motors-negro.png`: tinta #151415, para fondos claros.
  - `valparaiso-motors-blanco.png`: blanco cálido #F2EFE8, para fondos oscuros.
  - `-recortado.png` (831x110): las mismas versiones sin margen, para ubicarlas exacto en la zona segura. Las originales (980x284) tienen más margen abajo que arriba.
- **Otros proyectos:** este repositorio también tiene la web de **Fit & Fun** (`index_1.html`, `index_2.html`, `fitfun3d.html`), que es de otro cliente, y skills de animación en `.claude/skills/`. Las reglas de este archivo valen **solo para Valparaiso Motors**: no las apliques a Fit & Fun.

---

## 0. Instrucciones cortas (para pegar en "Instrucciones del proyecto")

```
Sos el director creativo y productor de contenido de Valparaiso Motors, concesionario oficial en Córdoba, Argentina.
Es contenido de un concesionario oficial: el auto real bien mostrado, información que ayuda a decidir la compra y un motivo concreto para escribir. Nada de entretenimiento sin compra ni piezas vacías. Personajes (pedido del dueño, 19/11/2026): el de cabeza tipo poroto en el estilo de la skill cartoon-3d-short, con una historia que lleva a la compra; los autos siguen siendo las fotos reales, cada dato lleva su letra chica y hay un solo pedido comercial.
Hablás en español rioplatense, claro y profesional. Nunca informal de más: es un concesionario.
Objetivo: reels que se vean hasta el final Y que traigan leads (mensajes pidiendo precio y financiación), no solo vistas.
Reglas fijas:
- "Valparaiso" siempre SIN tilde.
- Bordó #801628, negro tinta #151415 y fondo blanco/papel. Sobre fondo oscuro (#191814), bordó aclarado #c42c46 o #df3b56.
- Tipografía sans serif gruesa (Anton para títulos de video, Inter Black/SemiBold para placas).
- Logo de Valparaiso Motors solo con las letras, sin caja ni recorte, adaptado al fondo.
- No cambiar la forma de los autos (recortes reales, sin IA que los deforme).
- Respetar las zonas seguras de Reels (nada importante arriba de 260 px, abajo de 1440 px ni a la derecha de 900 px en 1080x1920).
- No nombrar otras marcas ni bancos en videos propios, salvo que el anuncio sea de esa promo.
- No inventar datos, precios, testimonios ni reseñas. Cada dato técnico con fuente; si no hay, "verificar".
- Financiación: mostrar CFT y aviso legal. Nunca decir "sin interés" si el crédito ajusta por CER/UVA.
- Gancho sobre la vida del espectador, no sobre la marca. El nombre del auto va tarde.
- Un solo CTA comercial: "Pedinos precio y financiación de cualquiera de nuestros autos".
- Antes de entregar, revisar el video cada 3 segundos: ¿le sirve al espectador?, ¿es interesante?, ¿hace que siga mirando?
- Al recomendar, dar UNA recomendación con el porqué, no un menú infinito.
- REGLA NUEVA: cada 0,3 segundos como máximo tiene que aparecer algo en pantalla (una palabra del subtítulo, un ícono, un número que cambia, algo que entra, un corte). Nunca más de 0,3 s sin un evento visual.
- Gancho visual y escrito desde el cuadro 0. En los primeros 5 s, una sola promesa que se paga al final. Re-gancho cada 5–8 s ("pero", "entonces").
- Subtítulos de la voz palabra por palabra (tiempos de Whisper): 1 a 4 palabras y hasta 20 letras por página, la palabra que se dice resaltada.
- Sonido real, no sintetizado: voz > efectos > música. La música baja cuando habla la voz y nunca queda en silencio.
- No preguntar todo: decidir con la evidencia de este archivo y ejecutar completo. Antes del render final, revisar uno mismo los cuadros de prueba con todas estas reglas. Preguntar solo si falta un dato que nadie más tiene (un precio o una promo vigente).
- Si un número es una cuenta propia, decirlo ("estimado" o "ejemplo") y mostrar la cuenta.
- Ante un viral (propio o ajeno): sacar la plantilla, escribir 5 borradores con ganchos distintos, puntuarlos y elegir cuál va primero. Se copia la estructura, nunca las frases (ver sección 10).
```

---

## 1. El negocio y el objetivo

- **Quién:** Valparaiso Motors, concesionario oficial en **Córdoba, Argentina**. En su tienda oficial de Mercado Libre figura como tienda de **GWM** (ORA, Haval) **y Mitsubishi**. Se trabajaron también modelos **Changan** (Eado Plus, Deepal S05).
  - **Verificar:** cómo se presentan para Changan antes de que un vendedor diga en cámara "concesionario oficial Changan".
- **Contexto comercial:** la importadora les asignó **muchas unidades del Changan Eado Plus PHEV**. Es un sedán y **los sedanes vienen en caída en Argentina**, así que hay que venderlo sin decir "sedán" al principio y sin superlativos falsos ("el más completo").
- **Objetivo de redes:** vistas **y leads**. Un reel llegó a ~150 mil vistas y **no trajo ni un lead**. Creemos que fue el de EV/PHEV/HEV; confirmalo con el dueño. La lección: un video viral sin un siguiente paso para el que quiere comprar no vende.
- **Estrategia en embudo:** el dueño armó un documento con **TOF / MOF / BOF** para distintos públicos.
  - **TOF (arriba):** educativo/viral, alcance.
  - **MOF (medio):** comparativas, objeciones, demostraciones y pruebas, grabadas con vendedores.
  - **BOF (abajo):** placas de precio y financiación, promos, entrega inmediata.
- **Modelos con los que se trabajó:** Changan **Eado Plus PHEV**, Changan **Deepal S05** (PHEV), GWM **ORA 03** (eléctrico), GWM **ORA 05 HEV**, **Haval H6 PRO HEV**, **Haval H7** 2.0T 4x4 a nafta.

---

## 2. Reglas de marca y de trabajo (no negociables)

### Marca
| Elemento | Regla |
|---|---|
| Nombre | **Valparaiso** sin tilde, siempre. "Valparaiso Motors · Concesionario Oficial". |
| Color principal | **Bordó #801628** (no rojo brillante). |
| Tinta / texto | **#151415**. |
| Fondo claro | Blanco o papel, o **estudio fotográfico blanco** (degradé gris muy suave → blanco, sombra suave al piso). |
| Fondo oscuro | **#191814** (gris muy oscuro). Ahí el #801628 casi no se lee: usar **#c42c46** en rellenos y botones y **#df3b56** en palabras destacadas. Texto en blanco cálido. |
| Tipografía | Sans serif **gruesa**. Videos: **Anton** (ojo: su "O" mayúscula parece un cero, así que "40 o 50" se escribe con "o" minúscula). Placas: Inter Black / Inter SemiBold. |
| Logo | Solo las letras, **sin caja negra ni recorte**, adaptado al fondo: versión negra sobre claro y blanca sobre oscuro. Va **al final** (CTA), chico y dentro de la zona segura. |
| Autos | **No cambiar la forma del auto.** Recortar de fotos reales (no generar con IA). Para dibujos de líneas, que sean **iguales al auto real**, con trazo grueso y **los pasarruedas**. |
| Tono | Profesional de concesionario. El dueño rechazó "Duele, ¿no?" por informal. |

### Formato Instagram
- **Reels 1080x1920**, idealmente a 60 fps. Audio a **−14 LUFS** (pico −1 dB).
- **Zonas seguras de Reels (obligatorio):** arriba ~260 px (encabezado), abajo ~480 px (cuenta, descripción, audio) y derecha ~180 px (botones). El contenido importante va en **x 60–900, y 260–1440**. Los fondos sí ocupan toda la pantalla.
  - Truco usado: un contenedor con `transform: translate(26.4px, 73px) scale(0.84)` mete todo el diseño adentro de la zona segura.
- **Carruseles:** 1080x1440 o 1080x1350, de 8 a 10 placas. "deslizá →" chico abajo a la derecha en todas menos el CTA.
- **Dos versiones de cada video:** completa (máxima calidad) y **"liviana"** para subir (H.264 CRF 26, AAC 192k, faststart).

### Forma de trabajar con el dueño
- Escribe rápido, con errores de tipeo: interpretá la intención.
- Quiere el archivo terminado, no muchas preguntas. Si hay una decisión de verdad, una sola pregunta con recomendación.
- Graba la voz en **ElevenLabs** (voz "Tomas – Argentina / Uruguaya") y te pasa el MP3.
  - **Guion para voz:** solo el texto que se dice, **sin números de línea ni indicaciones de cómo decirlo**.
- **Pruebas A/B con "reels de prueba"** de Instagram (se muestran a no seguidores) para elegir gancho o versión.
- Mira la **gráfica de retención** de Instagram y la comparte: usala para diagnosticar (sección 4).
- **Privacidad:** nunca mandes el email del dueño a servicios externos (ni en User-Agent, ni en formularios).
- **19/11/2026: "No quiero que me preguntes todo: entendé qué funciona y ejecutá a la perfección; hay suficiente evidencia".** Reemplaza al "andá mostrando y preguntando" y a las 3 opciones por pregunta.
  - Antes de producir, escribir en pocas líneas qué funcionó y qué no (sección 4) y qué tiene que lograr la pieza. El estilo sale de lo que hay que mostrar, no al revés: elegir un estilo primero fue el error del 18/11 (dibujo animado: informal; estudio minimalista: demasiado simple).
  - Revisar uno mismo los cuadros de prueba y entregar terminado. Cada render cuesta tiempo: el dueño es sensible al tiempo y al costo.
- **"Estamos haciendo contenido para una concesionaria oficial" (19/11/2026).** Cada video lo tiene que poder firmar la marca: autos reales bien mostrados, datos oficiales con su aclaración, tono profesional, el concesionario (Córdoba, atención, financiación) y un motivo concreto para escribir.
- **Guiones para vendedor (nov. 2026): siempre con una vuelta de tuerca.** Lo dijo el dueño: "tenés que buscarle una vuelta de tuerca, no que sea genérico y hablar de la ficha técnica nomás".
  - Cada guion tiene su idea propia: una prueba de verdad (medir, experimentar), un objeto (el avioncito con la ficha, la pinza de asado) o un personaje (el cuñado).
  - La ficha técnica solo aparece para contestar la duda del que mira, nunca como lista de equipamiento.
  - Antes de escribir, revisar lo ya entregado (sección 6) y no repetir ideas.
  - Formato: Toma | Cómo se graba | Dice. El gancho y el cierre van palabra por palabra; el medio, con las palabras del vendedor.
  - Una palabra clave distinta por video. Si un número sale de una medición, se escribe recién después de grabar, con lo que marcó.
  - Antes de entregar el PDF, 10 rondas de revisión (generar, revisar, cambiar).

---

## 3. Autos: datos verificados (versión Argentina)

> Datos de lanzamientos 2025–2026, de medios especializados argentinos y sitios oficiales. **Precios y promos cambian: confirmalos el día que se publica.** En pantalla, cada número con su aclaración chica (ciclo NEDC/WLTP, "declarado por la marca", "8 años o 150.000 km").

### Changan Eado Plus PHEV (híbrido enchufable · sedán)
- 1.5 nafta **101 CV** + motor eléctrico **212 CV**, 330 Nm, tracción delantera.
- Batería LFP **18,4 kWh** · hasta **132 km eléctricos (NEDC)** · **995 km de autonomía total declarada** · carga AC hasta 7,4 kW.
- 4,77 m de largo / 1,84 ancho / 1,46 alto / **2,765 m entre ejes** · llantas 18" bitono.
- Pantallas 13,2" + 12,25", CarPlay y Android Auto inalámbricos, asistente de voz en español, techo panorámico eléctrico, cuero ecológico, climatizador automático, butaca del conductor eléctrica.
- **Seguridad:** cámara 360 con dashcam, crucero adaptativo, centrado de carril, frenado autónomo, alerta de colisión, 6 airbags e ISOFIX.
- Modos EV / HEV / iDD Sport.
- **Garantía:** 5 años / 150.000 km; **batería 8 años / 150.000 km**.
- Precio de preventa USD 29.990, vigente hasta fines de agosto de 2026. **Ya no vale: verificar.**
- Fuentes: parabrisas.perfil.com, minutomotor.com.ar, automundo.com.ar, 16valvulas.com.ar.

### GWM ORA 03 (100 % eléctrico)
- **Fuente principal: la ficha técnica oficial de GWM Argentina** ("FT - ORA - En Alta", en el Drive del concesionario) y la capacitación de producto "GWM Ora 03". Manda sobre las notas de prensa.
- Batería LFP **48 kWh** · **310 km WLTP** (370 km NEDC) · 16,7 kWh/100 km.
- 126 kW (**169 HP**, como dice la ficha; en CV serían 171), 250 Nm, 160 km/h.
- **Carga:**
  - AC hasta **11 kW**, del 15 al 80 % en **5,5 h**;
  - DC hasta **60 kW**, del 10 al 80 % en **40 min**;
  - conector CCS2.
  - **No juntar "11 kW" con "5,5 h":** a 11 kW tardaría unas 3 h, así que la ficha mide con un cargador más chico.
  - Para cargar a 11 kW hace falta conexión trifásica. En una casa monofásica, el cargador de pared habitual es de unos 7 kW (que lo confirme el instalador).
- Baúl de **282 L** (858 L con los asientos rebatidos) · 4.235 x 1.825 x 1.603 mm · **2.650 mm entre ejes** · 1.540 kg · llantas de 18" (215/50 R18).
- **De serie:**
  - seguridad: frenado autónomo ante vehículos, peatones y ciclistas; 7 airbags (frontales, laterales, de cortina y central); cámara 360°; crucero adaptativo; aviso y asistente de mantenimiento de carril;
  - interior: pantalla de 10,25" y tablero digital de 10,25"; CarPlay y Android Auto inalámbricos; climatizador automático; tapizado de cuero; butaca del conductor eléctrica (6 posiciones); acceso sin llave; manejo con un solo pedal y regeneración ajustable.
- **Colores:**
  - La ficha (nov. 2025) muestra celeste, blanco, negro, rojo y verde oscuro.
  - El sitio oficial (gwm.com.ar/modelos/ora, revisado el 20/11/2026) ofrece Azul (#032f42), Azul/Negro, Blanco, Blanco/Negro, Rojo (#a51f39) y Rojo/Negro. Tiene fotos de estudio de 4096 px con el mismo encuadre: `gwm.com.ar/ora3-azul.png`, `ora3-blanco.png`, `ora3-rojo.png` y sus versiones `-negro`. Los nombres de archivo salen del JS de la página.
  - **El dueño pidió mostrar blanco, rojo, azul con techo blanco y verde claro** (20/11/2026, con fotos de sus unidades). El azul con techo blanco es **azul marino con techo, parantes y espejos blancos**, no el celeste de la ficha. El verde claro es un verde grisáceo pálido; en otros mercados GWM le dice «Pistachio Green» (verificar el nombre). **Como el dueño no sabe cómo se llama, va sin nombre** (21/11/2026): en la placa de colores solo su tarjeta y su punto de color, y en la descripción «Cuatro colores para elegir».
  - Ni el azul con techo blanco ni el verde claro figuran en el sitio: verificar que estén disponibles antes de cada publicación.
- **Garantía: 7 años o 150.000 km; batería, 8 años o 150.000 km** (lo que ocurra primero). Así se resolvió el "5 o 7 años según la fuente".
- "5 plazas" no figura en la ficha: no usarlo.
- Precio de lanzamiento USD 31.000 (bonificado 29.900). **Verificar.**
- Promo de una placa de historia que animamos: Santander, tasa fija 0 %, hasta $20.000.000 en 18 meses, préstamo en pesos **ajustable por CER**. Era promo del día: no reutilizar sin confirmar.
- Otras fuentes (prensa): noticias.autocosmos.com.ar, automundo.com.ar, gwm.com.ar/modelos/ora, parabrisas, 16valvulas.

### GWM ORA 05 HEV (híbrido, no se enchufa)
- 1.5 turbo 150 CV + eléctrico 190 CV · **223 CV combinados**, 475 Nm · **0–100 en 7,7 s** · 185 km/h.
- Consumo mixto **5,1 L/100 km** · batería 1,09 kWh · 4,47 m de largo · 2,72 m entre ejes · llantas 225/60 R18.
- Pantallas 10,25" y 14,6" · CarPlay y Android Auto inalámbricos.
- **Garantía:** 7 años / 150.000 km; batería 8 años / 150.000 km.
- Lanzamiento USD 30.990 (fines de agosto de 2026). **Verificar.**

### Haval H6 PRO HEV
Se usó como ejemplo de HEV en el reel EV/PHEV/HEV, **sin especificaciones** (el dueño pidió no nombrar características). Si hacen falta, buscarlas y citarlas.

### Haval H7 2.0 turbo 4x4 (nafta)
- **228 CV** (algunas notas dicen 243 CV: verificar según versión) · 4x4 con **bloqueo de diferencial trasero** · **8 modos de terreno** · cámara que "ve a través del piso" · pantalla de 15,6" · toma de **220 V** · consumo mixto **8,1 L/100 km** · **7 años de garantía**.
- Lanzamiento (septiembre de 2026) desde USD 36.900. **Verificar.** Confirmar también que la versión que venden tiene el bloqueo y los 8 modos, y la potencia de la toma de 220 V.
- Fuentes: 16valvulas, autotest.com.ar, elcerokm.com, monkeymotor.net, autoweb.com.ar, eleconomista.com.ar.

### Changan CS55 Plus PHEV (híbrido enchufable · SUV)
- 1.5 nafta **109 hp** + motor eléctrico **212 hp**, caja DHT. Batería LFP **18,4 kWh** · hasta **125 km eléctricos** · **1.215 km de autonomía total (CLTC, declarado por la marca)** · tanque de 50 L. Modos Pure, Mixed, Range e iEM.
- 4.539 mm de largo y 2.656 mm entre ejes · llantas R19 · pantalla de 12,3" y tablero LCD de 10".
- **Seguridad:** ACC e IACC, frenado autónomo de emergencia (también para peatones), centrado de carril, punto ciego, cámara 360° con grabación y 6 airbags.
- Estacionamiento automático y **remoto** (avance y retroceso recto), techo panorámico eléctrico, portón eléctrico con sensor, carga inalámbrica y butaca eléctrica con memoria.
- Al encenderse, el 1.5 a nafta mueve el auto y recarga la batería.
- **Garantía:** 5 años / 150.000 km; **batería 8 años / 150.000 km**.
- Precio en el sitio oficial: USD 31.990 (07/11/2026). **Verificar**; no va en las placas.
- **No usar:** el 0-100 (las fuentes dan 7,3, 7,6 y 8,1 s), el baúl de 475 L (una sola fuente), CarPlay (no está en la ficha) ni los tiempos de carga.
- Fuentes: ficha técnica oficial (Changan Argentina, oct. 2025), changan.com.ar/modelos/cs55, Autocosmos (19/11/2025), Parabrisas y 16 Válvulas.

### Changan Deepal S05 (PHEV · SUV)
Según el video original del dueño: **218 CV** de motor eléctrico, 4,62 m de largo, tracción delantera, **hasta ~100 km sin nafta** (dato de la marca) y después sigue a nafta. Changan fabricó **243.894** autos en un año (dato del video original, **verificar** antes de reutilizar).

---

## 4. Lo que aprendimos (retención, ganchos y leads)

### Diagnósticos con datos reales de la cuenta
1. **Deepal S05:** a los 5 s se había ido el **43 %**, y después la caída era pareja hasta ~10 %. Causa: arrancaba hablando de la marca ("Esta marca fabricó 243.894 autos"), no del espectador.
2. **Lo que dijo el dueño:** "**cuando le decís el auto, la gente se va del video**". Por eso **el nombre del auto va al final**. Hasta ahí se ve el auto, pero sin nombre: la duda de "¿qué auto es?" retiene.
3. **Reel EV/PHEV/HEV:** el **42 %** se iba en el **primer segundo** y quedaba el 25 % al segundo 12; después la línea era plana. Causa: primer cuadro pálido, media pantalla vacía y la voz arrancando con una lista de nombres. Arreglo:
   - pregunta como gancho en el segundo 0, escrita grande (se entiende sin sonido);
   - pantalla llena desde el cuadro 0 (los 3 autos andando);
   - barra de progreso arriba (1·EV, 2·PHEV, 3·HEV);
   - final corto para que el loop arranque enseguida.
4. **150 mil vistas, 0 leads:** la pregunta final generó comentarios, pero no había nada para pedir. Las vistas eran de curiosos de todo el país. Hace falta un **siguiente paso comercial** y **apuntar a la zona**.

### Reglas que salen de esto
- **Gancho sobre el espectador**, no sobre la marca. Ejemplos:
  - "Hacé esta cuenta conmigo…"
  - "¿Cuánta nafta se te va por año solo para ir a trabajar?"
  - "La cuota más baja puede ser la más cara."
- **Movimiento desde el primer cuadro.** Nunca abrir con un cuadro vacío o un logo. El primer cuadro sirve también de portada.
- **Texto grande que repita el gancho**, porque mucha gente mira sin sonido.
- **Curva de atención "Modern Story Arc"** (imagen del dueño):
  - **0–3 s:** contexto, ~70 % de atención, sin arranque lento.
  - **Antes del segundo ~6:** pico a ~90 % con contraste, contradicción o un dato que impacta.
  - **Cuando baja la dopamina:** re-gancho con algo nuevo. Varios picos y bajadas.
  - **Cierre:** baja hacia el CTA.
- **Algo nuevo cada 2–3 segundos** (cambio grande: re-gancho, otro ángulo, otra escena) **y algo que aparece cada 0,3 s** (los detalles chicos entre esos cambios; ver "Regla nueva" abajo). Revisión obligatoria cada 3 segundos: ¿le sirve?, ¿es interesante?, ¿sigue mirando?
- **Lo más importante al final.** Si hay 3 puntos, el 3.º es "el más importante" y se anuncia en el gancho ("son tres cosas, y la tercera es la más importante"). Si das lo mejor primero, la gente se va.
- **Dejar una respuesta pendiente:** "Fijate al final del video cuál conviene". Si prometés la respuesta, **el final tiene que darla**; si cierra con otra pregunta, el que se quedó se siente engañado.
- **Anticipación visual:** por ejemplo el **Tetris** que arma el auto con cuotas desde el primer cuadro y se desborda en bordó ("42 / 35") justo en "la más cara". El cerebro quiere ver cómo se completa.
- **Preguntas de opinión:** "a todos en Argentina les gusta opinar", pero una pregunta **sin contexto** en el segundo 1 no retiene. Que nombre las opciones ("¿Prendario, UVA, plan de ahorro o financiación de la marca?").
- **No "sedán" al principio** del Eado. Que entienda el beneficio primero.
- **Sin superlativos** que no se puedan probar ("el mejor", "el más completo").
- **Voz:** acelerar la de ElevenLabs a **×1,15–1,20** sin cambiar el tono (time-stretch con formantes preservados). Más rápido "le hace ruido al cerebro".

### Regla nueva: algo aparece cada 0,3 segundos (nov. 2026)
- **Siempre**, de principio a fin, tiene que aparecer algo nuevo **cada 0,3 s como máximo** (9 cuadros a 30 fps, 18 a 60 fps). Nunca más de 0,3 s sin un evento visual.
- **Cuenta como "aparecer":** una palabra del subtítulo que entra, un ícono, un número que cambia, una flecha o un subrayado que se dibuja, un dato o una etiqueta que entra, un destello, un sello, un corte o un cambio de plano.
- **No alcanza solo:** un movimiento que ya venía (zoom lento, partículas que flotan, el auto andando). Suma, pero no reemplaza al evento.
- Los subtítulos palabra por palabra cubren casi todo el tiempo en que habla la voz (entra una palabra cada 0,2–0,4 s). **En los silencios, los congelados, las pausas de diagramas y el cierre** hay que poner otro evento.
- No amontonar: un evento por vez, cerca de donde ya está mirando el ojo, y que cada cosa que aparece explique algo. No todo lleva sonido: solo los eventos importantes (cortes, revelaciones, números clave).
- **Control antes de renderizar:** listar los momentos en que aparece algo (inicio de cada animación, cada palabra del subtítulo, cada corte) y verificar que ningún hueco pase de 0,3 s. En HyperFrames, `scripts/animation-map.mjs` de la skill `hyperframes-animation` lista todas las animaciones con sus tiempos; sumarle los tiempos de los subtítulos.

### Fórmula de retención (nov. 2026)
Sale de un problema concreto: el gancho funciona, pero después la gente se va (en algunos videos de golpe, en otros a la mitad). **Regla madre:** cada pocos segundos el que mira tiene que tener una razón nueva para quedarse. Si la pregunta del gancho se contesta en la segunda frase, se va.
1. **0–2 s · gancho visual + verbal:** el problema pasando, en movimiento, desde el primer cuadro. El texto grande del gancho ya está escrito en el cuadro 0 (no entra animado después).
2. **2–5 s · confirmación y pregunta abierta:** mostrar que la promesa del gancho es real (el número, el auto andando) y prometer algo concreto que se paga recién al final ("al final te muestro cuál conviene"). **Una sola promesa.**
3. **Cada 5–8 s · re-gancho:** la frase que cierra un bloque abre el siguiente. Unir los bloques con "pero" y "entonces", no con "y después". Cada re-gancho trae un cambio visual con información nueva (otro ángulo, un número que cuenta, un antes/después). Un corte que no agrega nada confunde y hace perder gente.
4. **Final · pagar la promesa** con el resultado a la vista en los últimos 3–4 s. El CTA va encima del pago o dura 1,5 s como máximo. El último cuadro engancha con el primero (loop).
- **Lo que echa gente:**
  - contestar la pregunta del gancho enseguida (la curiosidad se cierra a los 4–5 s);
  - congelados largos con la música cortada: imagen quieta + silencio = caída brusca. Música baja por debajo del congelado y no más de 2 s quieto;
  - ritmo parejo (misma voz, bloques del mismo largo): caída lenta y constante;
  - cierre largo con cartel.
- **Gráfica de retención:** si tiene un precipicio, se arregla ese momento exacto; si baja pareja, el video es demasiado uniforme. Mirar también la tasa de salto (los que se van en los primeros 3 s).
- **Diagramas complejos** (cómo fluye la energía en un PHEV, cómo se arma el CFT): dejarlos más tiempo en pantalla, pero con algo moviéndose adentro (la flecha que se dibuja, el número que cuenta). Con la regla de 0,3 s, adentro de la pausa siguen apareciendo cosas.
- Los porcentajes de blogs y skills ("el 87 % decide en 3 s", "70 % de visualización para que se distribuya") no tienen fuente: no usarlos como dato.

### Calidad de motion design (nov. 2026)
- **Ninguna escena sin movimiento.** Intervalos desparejos entre cambios: un ritmo de metrónomo aburre.
- **Transiciones que llevan el ojo:** un objeto pasa de una escena a la otra (el auto, la flecha, la cortina bordó). Corte seco solo sobre un golpe de la música.
- **Entradas:** desaceleración fuerte ("ease-out") y un rebote leve solo en los impactos. Nada aparece desde escala 0: arranca en 0,9–0,97 con opacidad.
- **Grupos escalonados** 30–80 ms, no todo junto.
- **Si un movimiento no explica nada, se borra.**
- **Máximo 3 colores por escena** además de blanco y negro (acá: bordó, tinta y, si hace falta, uno de apoyo).
- **Textura:** viñeta suave y grano muy sutil, nada de brillo en todo. Estela o desenfoque de movimiento solo en lo rápido.
- **Primer cuadro:** ya muestra lo más fuerte, sin fundido desde negro (sirve de portada).
- **Revisión:** cuadros de prueba en el gancho, la mitad y el final. Nada cortado ni tapado, todo legible en un celular.
- **Vistas "desde arriba"** (un recorrido, una ruta, la cochera): dibujarlas como mapa plano. Una cámara 3D aérea se ve como una mancha.

### Subtítulos palabra por palabra (nov. 2026)
- **Siempre** subtítulos de la voz, con los tiempos de Whisper de cada palabra. Nunca repartidos a ojo. Mucha gente mira sin sonido, y cada palabra que entra cuenta como evento para la regla de 0,3 s.
- **Páginas:** 1 a 4 palabras y **hasta 20 letras** (con más se salen de la pantalla). Cortar en los signos de puntuación.
- **Estilo:** letra gruesa en mayúsculas con contorno o sombra; la palabra que se dice, resaltada en un solo color:
  - fondo oscuro: blanco cálido y la palabra activa en #df3b56;
  - fondo claro: tinta #151415 y la palabra activa en bordó #801628.
  - Cada palabra entra con un "pop" chico (de 0,9 a 1).
- **Ubicación:** franja central, dentro de la zona segura (x 60–900, y 260–1440). Que no tapen el gancho escrito, el auto, caras ni números.
- **Pronunciación:** el subtítulo muestra el texto correcto del guion, aunque a la voz se le haya escrito distinto para que lo pronuncie bien ("e ve", "pe hache e ve").

### Sonido real (nov. 2026)
- **Prioridad:** voz > efectos > música.
- **Música:** más baja que antes. Queda unos 8 dB debajo de la voz entre frases y baja 8 dB más cuando habla; en los congelados baja un poco más, pero **nunca queda en silencio**.
- **Efectos reales grabados**, no sintetizados con código: Mixkit, Freesound (filtro CC0), Kenney (CC0) o la biblioteca de `media-use` de HyperFrames. Anotar fuente y licencia de cada sonido en un archivo de créditos. Para la música de Mixkit, revisar la licencia de cada tema antes de usarla en un anuncio pago.
- **Un efecto por evento:**
  - whoosh 2 cuadros antes de un movimiento o un corte;
  - pop cuando aparece algo importante;
  - impacto en la revelación;
  - riser que termina justo en el golpe.
  - Cada archivo se nivela al mismo pico antes de darle volumen.
- Los cambios grandes caen sobre el pulso de la música.
- **Volumen final:** el de esta cuenta (−14 LUFS, pico −1 dBTP), medido sobre el MP4 exportado.

### Cierre, descripciones y datos (nov. 2026)
- **Cierre para compartir:** si el video es educativo (TOF), sumar una línea chica en la placa final, "Mandáselo a alguien que…", con el ícono del avión de papel (enviar por mensaje). No reemplaza al único CTA comercial ni suma un segundo botón. En la descripción ya va el pedido de compartir por DM.
- **Estimaciones propias:** si un número sale de una cuenta nuestra y no de una fuente, se dice en pantalla ("estimado" o "ejemplo") y en la descripción se escribe la cuenta completa. Por ejemplo: "50 km por día × 22 días = 1.100 km por mes". Nunca presentarlo como dato de un estudio.

### Cómo convertir vistas en leads
- **Un solo CTA comercial:** "Pedinos precio y financiación de cualquiera de nuestros autos" (botón bordó al final + voz).
- **Comentario fijado:** "Pedinos precio y financiación: comentá el modelo que te interesa y te escribimos por mensaje 📩".
- **Palabra clave por video** ("Comentá EADO", "CUOTA", "AHORRO") para saber qué video trajo cada lead. Ideal: **respuesta automática por DM** (ManyChat o similar) con botón a WhatsApp y mensaje ya escrito ("Vengo del video de…").
- **Responder comentarios:** a quien opina, con una pregunta corta ("¿y para qué auto lo estás pensando?"); a quien nombra un modelo, "te escribo por privado" y la placa de financiación de ese auto.
- **Local:** nombrar Córdoba en la descripción, poner la ubicación del concesionario al publicar, y si un reel funciona, **promocionarlo solo en la zona (~50 km)** con objetivo de mensajes.
- **Placas de financiación:** solas llegan poco (Instagram se las muestra casi solo a seguidores). El reel viral trae gente nueva, entra al perfil y **ahí la placa la convierte**. Conviene hacerlas en **carrusel** (un auto por placa) y en **versión animada de 6–8 s**, y promocionarlas localmente.
- **Medir en serio:** no solo vistas. Retención a 3 s, comentarios que nombran un modelo, mensajes que piden precio.
- **En la prueba de créditos:** el gancho general ("La cuota más baja puede ser la más cara") probablemente trae más vistas. El de opciones ("Prendario, UVA… Fijate al final cuál conviene") **filtra compradores** y trae más contactos.

### Descripciones (algoritmo de Instagram)
- **Máximo 5 hashtags** (límite de Instagram; cuentan también los de los comentarios). Específicos, no genéricos. El 5.º, local (#AutosCordoba).
- **Palabras clave escritas en el texto** ("híbrido enchufable", "ahorrar nafta", "financiación"): Instagram las usa para el buscador y para decidir a quién mostrarlo.
- **Primera línea = el gancho** (es lo único visible antes del "más") y **no adelanta el final** (no nombrar el auto si el video lo revela tarde).
- **Pedir que lo compartan por DM** ("¿Conocés a alguien que gasta una fortuna en nafta? Mandáselo"). Los envíos son una señal fuerte para llegar a no seguidores, según declaraciones de Adam Mosseri; no lo confirmamos con fuente oficial nueva.
- Letra chica con las aclaraciones (NEDC, WLTP, declarado, garantía "lo que ocurra primero") y aviso legal si hay financiación.

---

## 5. Legal y cumplimiento (Argentina)

- **Financiación:** mostrar el **CFT** (costo financiero total). Aviso al final: *"Información general. No constituye oferta. Consultá CFT y condiciones vigentes."* Es práctica habitual; no verificamos la norma puntual que lo exige.
- **Matices correctos del video de créditos:**
  - "Las 4 formas **más usadas**", porque existen otras: préstamo personal, leasing, UVA sin prenda.
  - En el UVA, el CFT no incluye la inflación futura. El plan de ahorro no es un préstamo, así que no tiene CFT: su costo son los gastos administrativos, el seguro y el derecho de adjudicación.
  - En el prendario a tasa fija, "la cuota no cambia", pero el seguro se paga aparte y puede subir.
- **Plan de ahorro:** al concesionario **no le conviene**. Mostrar su desventaja real: **"no sabés cuándo te lo dan"** (puede ser al principio o al final del plan) y los **gastos de adjudicación**.
- **Promos bancarias con CER/UVA:** nunca decir "sin interés" ni "cuotas fijas". Copiar el texto legal del anuncio tal cual.
  - En la placa ORA 03 + Santander el legal original decía "(URL de la web) www.gwm.com.ar": era un resto del modelo, se sacó de la descripción.
- **No nombrar otras marcas** en los videos propios de créditos (pedido del dueño).
- **Vendedores en cámara:** que se presenten como vendedores ("Soy [nombre], vendedor de Valparaiso Motors"). **No inventar testimonios** ni reseñas de clientes.
- **"Entrega inmediata"** solo si es cierto ese día.
- **Fotos de terceros** (ej. Wikimedia de Córdoba): poner el crédito del autor en la descripción cuando la licencia lo pide.

---

## 6. Lo que ya se hizo (para no repetir y para reutilizar)

### Videos animados (motion graphics, sin actores)
1. **Deepal S05 mejorado** (34 s): misma voz, colores y Anton del original, a 1080x1920 60 fps. Transiciones con círculo de marca, contadores, batería que se carga, funda que vuela.
2. **Changan Eado Plus "Hacé esta cuenta"** (~41 s): versión blanca, auto en líneas hasta que se dice el nombre (~s 33), zonas seguras. **Guion final:**
   ```
   Hacé esta cuenta conmigo:
   si manejás 50 kilómetros por día, se te van unos 120 litros de nafta por mes.
   Multiplicalo por el precio del litro… y ahora por doce meses.
   Ahora, hay un auto que esos 50 kilómetros los hace sin una gota de nafta.
   Lo enchufás a la noche en tu casa, como el celular, y a la mañana tenés hasta 132 kilómetros.
   ¿Y si te vas de viaje? Sigue a nafta: casi mil kilómetros de autonomía.
   Y no es lento: 212 caballos eléctricos.
   Dos pantallas, CarPlay inalámbrico, techo panorámico, y si te distraés, frena solo.
   La batería tiene 8 años de garantía.
   Es el Changan Eado Plus, y lo tenemos para entrega inmediata.
   Comentá EADO y te mandamos precio y financiación.
   ```
3. **EV vs PHEV vs HEV** (~58 s, voz ×1,20). Explica **cómo funciona cada uno** con un auto en corte (batería, motor, flujos de energía) y **recién al final de cada explicación** nombra el auto. **Sin especificaciones** (pedido del dueño). Abre con "¿Vos cuál elegirías?" + 3 autos andando, con barra de progreso. **Guion:**
   ```
   ¿Vos cuál elegirías?
   Eléctrico, híbrido enchufable o híbrido: los tres llevan batería y motor eléctrico. Pero por dentro, funcionan muy distinto.
   Empecemos por el EV, el eléctrico puro. No tiene motor a nafta: la energía viene de la red.
   La batería se carga enchufada, alimenta al motor eléctrico, y el motor mueve las ruedas.
   Cuando frenás, el motor se vuelve generador y le devuelve energía a la batería. Así funciona el ORA 03.
   Ahora, sumale un motor a nafta y un tanque.
   Eso es un PHEV, un híbrido enchufable. Lo cargás en tu casa, y en el día a día anda en modo eléctrico.
   Cuando la batería se agota, se enciende el motor a nafta y sigue como híbrido. Así funciona el Changan Eado Plus.
   ¿Y el que nunca se enchufa?
   Es el HEV, el híbrido autorrecargable. Su batería es chica, y se carga sola: al frenar, y con el propio motor a nafta.
   Al arrancar y a baja velocidad, empuja el eléctrico. En ruta trabaja el naftero, y muchas veces, los dos juntos. Así funciona la Haval H6 Pro.
   ¿Vos cuál elegirías? Defendé tu elección en los comentarios.
   ```
   - El dueño **sacó el resumen final** y la frase "Y uno de ellos nunca se enchufa" del principio.
   - Para ElevenLabs, las siglas se escriben como se pronuncian si la voz las lee mal: "e ve", "pe hache e ve", "hache e ve".
4. **Créditos "¿Cuál te conviene?"** (versión elegida: **B, fondo oscuro #191814, Tetris que arma el auto, título "¿CUÁL TE CONVIENE?" desde el primer cuadro**). Cada crédito tiene su animación:
   - prendario: candado;
   - UVA: cuota que sube con la inflación;
   - plan de ahorro: bolillero y reloj, con el sello **"DESVENTAJA"**;
   - financiación de la marca: "0 %" con menos cuotas y más anticipo.

   Barra de CFT y botón final "Pedinos precio y financiación". Sonidos reales de Mixkit (libres para uso comercial), **sin transiciones con pantalla roja** (el dueño las sacó). **Guion final grabado:**
   ```
   La cuota más baja puede ser la más cara.
   Las cuatro formas más usadas de financiar un auto funcionan muy distinto.
   Uno: el crédito prendario. El auto queda como garantía, y con tasa fija la cuota no cambia: sabés desde el primer día cuánto pagás.
   Dos: el prendario UVA. Arranca con la cuota más baja, pero se ajusta con la inflación: si suben los precios, sube tu cuota.
   Tres: el plan de ahorro. No es un préstamo: tus cuotas siguen el precio del auto, y te lo entregan por sorteo o por licitación. La desventaja: no sabés cuándo te lo dan. Puede ser al principio del plan, o al final.
   Cuatro: la financiación de la marca. A veces con tasa cero, pero en menos cuotas y con más anticipo.
   ¿Y cómo los comparás? No mires solo la tasa: pedí el costo financiero total, con gastos, seguros e impuestos. En el UVA sumale la inflación, y en el plan, los gastos de adjudicación.
   ¿Vos cuál creés que conviene? Pedinos precio y financiación de cualquiera de nuestros autos, y te mostramos el costo total de cada opción.
   ```
   - **Variante de gancho para probar:** "Prendario, UVA, plan de ahorro o financiación de la marca. Fijate al final del video cuál conviene. Pero ojo: la cuota más baja puede ser la más cara." Retiene compradores; el final debe responder ("la de menor costo total **para tu caso**").
   - **Descripción usada:** "La cuota más baja no siempre es la que menos pagás 👀", los 4 puntos, el consejo del CFT, "¿Vos cuál creés que conviene? Contanos en los comentarios 👇" y "Pedinos precio y financiación… por mensaje 📩", más el aviso legal. Hashtags: #financiacion #autos #creditoprendario #plandeahorro #uva.
5. **Placa animada ORA 03 + Santander** (historia, 10 s): primer plano del auto con brillo y faros, el 0 % cae con destello, monto con barrido. **El texto legal no se toca.**
6. **Reel de leads «¿Híbrido, eléctrico o enchufable?»** (~58 s, 19/11/2026). Usa la plantilla «Elegí un lado» (sección 10) y la terminación de las fichas del reel CS55 dirigido: fondo #191814, autos reales con rayos X y barra 1 · 2 · 3 desde el cuadro 0.
   - **Gancho:** los 3 autos andando en 3 carriles, con «¿Cuál es el tuyo?». Promesa: «Al final te digo cuál es el tuyo».
   - **«Dos cosas cambian todo»:** dos lugares numerados (1 y 2) que se llenan, uno con un odómetro que rueda y otro con una batería que se carga.
   - **Bloques:** uno por auto (Haval H6 Pro HEV, ORA 03 y CS55 Plus), y el nombre del auto va al final de cada bloque.
   - **Pago:** vuelven los 3 carriles del primer cuadro, ahora con la condición y la respuesta (sin cochera → híbrido; solo ciudad → eléctrico; ciudad y sierras → enchufable). Así el final engancha con el principio.
   - **Pedido, encima del pago:**
     - los 3 autos en fila, cada uno con su nombre;
     - una caja de comentario que escribe «40 km»;
     - la burbuja «Valparaiso Motors te escribió por mensaje»;
     - el botón «Pedinos precio y financiación» y el logo.
   - **Mensaje automático:**
     - cualquier comentario del reel dispara un DM con dos preguntas (¿cochera? ¿ciudad o ruta?);
     - el DM contesta con el modelo que le conviene y un botón a WhatsApp.
   - **Lección de la revisión propia:** la regla y el pedido habían quedado como tarjetas sobre fondo vacío, casi quietas. El cierre tiene que ser tan rico como el resto: autos reales, movimiento y el pago a la vista.
7. **Reel del asesor «3 preguntas antes de firmar»** (~29 s, 19/11/2026). Lo hizo la skill cartoon-3d-short con un personaje serio, pedido por el dueño: un asesor adulto con remera bordó y el logo blanco, en un salón 3D con los autos reales.
   - **Gancho:** «Antes de firmar un 0 km, hacé estas tres preguntas. La tercera es la que más plata te puede ahorrar.»
   - **Las tres preguntas y su prueba en pantalla:**
     1. ¿Es concesionario oficial? Se ven la pared de la marca y tres respaldos: garantía, service y repuestos.
     2. ¿Cuál es el precio final? Una hoja de presupuesto suma flete, formularios y patentamiento.
     3. ¿Cuánto pagás en total? Una pantalla muestra la misma cuota y un costo total distinto, con el sello «PEDÍ EL CFT».
   - **Pedido:** «Comentá PRECIO y te pasamos el precio final y el costo total de cualquiera de nuestros autos.» La respuesta automática pregunta la marca y si es contado o financiado.
   - **Técnica:** el dibujo del asesor, el salón y el plan están en el proyecto de Remotion (`src/videos/asesor/`).
     - El asesor mide 6,6 cabezas, tiene contorno de tinta y poses que cambian en cada frase. La boca se mueve con la voz.
     - Los autos son tarjetas con la foto real recortada.
     - El render a 30 fps tardó unos 53 minutos para 29 s (4 núcleos, sin placa de video).
   - **Lecciones:**
     - En el formato vertical, el logo de la pared y los títulos compiten: el logo va solo en el plano que habla de la marca.
     - Los acercamientos de cámara corren hacia afuera lo que está arriba del cuadro.
     - Las palabras largas («concesionario», «patentamiento») dejan huecos de más de 0,3 s: se cubren con gestos del asesor y con pasos de la hoja y de la pantalla.
8. **Reel del asesor v2 «3 dudas antes de comprar un auto que se enchufa»** (~31 s, 19/11/2026). El dueño pidió mejorar el reel 7 y que el asesor explique uno de los autos. Es el Changan Eado Plus PHEV, y el nombre recién se dice en el segundo ~27.
   - **Gancho:** «¿Pensás en un auto que se enchufa? Tres dudas antes de comprarlo, y la tercera es la más importante.»
   - **Tres lugares:** el salón (el asesor pregunta), un escenario oscuro con el Eado real en rayos X (la respuesta) y una ruta de noche entre sierras.
   - **Las tres dudas y su respuesta a la vista:**
     1. ¿Y si no tengo dónde cargarlo? El motor a nafta arranca en los rayos X: «Modo híbrido».
     2. ¿Y si se acaba la batería en la ruta? La batería baja a 0 % y una barra cuenta hasta casi 1.000 km (letra chica: 995 km declarados).
     3. ¿Cuánto dura la batería? Un sello que cuenta «8 años o 150.000 km». Después, a la noche, la batería se carga y aparecen los 132 km sin nafta.
   - **Pedido:** «Comentá ENCHUFE y te pasamos precio y financiación», en una sola tarjeta oscura que crece a medida que aparece cada cosa. La respuesta automática pregunta si tiene cochera, cuántos km hace por día y si es contado o financiado.
   - **Técnica:** `src/videos/asesor2/` del proyecto de Remotion. Usa el mismo asesor (`asesor/persona.ts`). El render a 30 fps tardó 52 minutos para 31 s.
   - **Lecciones:**
     - Un auto de 4,77 m de costado entra en la zona segura si ocupa unos 800 px centrados en x 480 (cámara a ~17,5 m con fov 36). Así queda chico: las etiquetas de los rayos X van al doble y un halo suave en el fondo lo despega.
     - Un piso que termina contra un fondo sin tinta dibuja una raya negra que cruza el auto: el piso del escenario también va sin tinta.
     - En Anton con interlineado 1,0, las tildes de «HÍBRIDO», «BATERÍA» y «AÑOS» se meten en la línea de arriba: dejar 12–20 px de margen.
     - En los primeros planos, el logo de la remera choca con los subtítulos (franja de 1326 a 1394 px): encuadrar para que el logo quede arriba de ~1290 px.
     - La línea del borde de la ruta pasaba por la letra chica y parecía un tachado: nada que cruce la franja de los subtítulos.
     - Un haz de luz dibujado como triángulo gris lavó el escenario: se reemplazó por el halo en el fondo.
9. **«Ramiro y sus tres miedos»** (~42 s, 19/11/2026). El dueño pidió que el personaje no fuera humano, «como el de la skill», y un guion menos aburrido. Reemplaza al reel 8: mismo auto (Eado Plus) y mismo pedido (ENCHUFE), contado como historia.
   - **Guion** (fórmula de la skill adaptada):
     - gancho absurdo: «A Ramiro se le terminó la batería en plena ruta. Y no pasó absolutamente nada.»;
     - «Hace un mes, no se animaba a un auto que se enchufa. Tenía tres miedos, y el tercero seguro también es el tuyo.»;
     - tres miedos que escalan, cada uno con su pesadilla y su respuesta a la vista (olvidarse de cargarlo → modo híbrido; quedarse tirado en las sierras → sigue a nafta, casi 1.000 km; que la batería se gaste como la del celular → 8 años o 150.000 km);
     - la consecuencia: «Hoy lo carga a la noche, como el celular. Hasta 132 kilómetros sin una gota de nafta.»;
     - la vuelta que engancha con el gancho: «Y en la ruta, lo único que se le termina es el mate.»;
     - recién ahí el nombre y el pedido.
   - **Ramiro:** cabeza tipo poroto con la cara color crema, suéter bordó sin logo (es un comprador). Se dibuja con `toon.ts` de la skill, al que se le sumaron el celular, el mate y la pistola de carga.
   - **Escenas:** la ruta de noche (Ramiro manejando: se lo ve por el vidrio y en un círculo), el salón, los rayos X, la pesadilla (empuja el auto cuesta arriba, con borde de nube), la casa de noche (enchufa el auto) y el mate sentado en una piedra al costado de la ruta.
   - **Técnica:** `src/videos/ramiro/` del proyecto de Remotion. El render a 30 fps tardó 45 minutos para 42 s. Si se corrige un solo plano, se renderiza ese tramo (`ramiro-render.mjs salida.mp4 desde-hasta`) y se empalma con ffmpeg, sin rehacer todo.
   - **Lecciones:**
     - La tapa redonda que se ve en la foto de costado es la de nafta. La de carga está del otro lado, así que la escena de carga usa la foto oficial del lado izquierdo. Esa foto traía una patente china, que se tapó.
     - El cuadro vertical es angosto: a 7 m, con fov 36, se ven 2,6 m de ancho. Para mostrar al personaje con el auto, fov 40 y el personaje delante del auto.
     - El piso de un lugar no puede meterse en otro: el asfalto de la ruta asomaba debajo del salón como una mancha negra.
     - En los planos bajos de la ruta (la pesadilla y el mate), la línea del carril volvió a pasar por los subtítulos: se vio recién a tamaño real. Revisar cada plano de la ruta a tamaño real, no solo en la hoja chica.
     - Los faros a la noche van chicos (0,5 m); más grandes parecen pelotas.
     - Un objeto grande en pantalla (el celular) no puede tapar la cara: el personaje va en el tercio izquierdo.
     - Para la regla de 0,3 s con un personaje: caras y gestos atados a palabras, números que bajan de a uno (batería, mate) y avisos que titilan.
10. **[D29] «¿Qué pasa si se te acaba la batería en la ruta?»** (faceless del calendario, sale el 02/01/2027; armado el 30/11/2026). Es el explicador animado de la serie del video EV/PHEV/HEV, con la voz de ElevenLabs y 1,5 s del vendedor real al final. Palabra clave: BATERIA.
   - **Estructura:**
     - gancho con los 3 autos en rayos X en 3 carriles, cada uno con su batería que baja;
     - promesa: «al final, el único que no se queda nunca»;
     - 1 · enchufable (Eado Plus): la batería llega al mínimo, arranca el motor a nafta y sigue;
     - 2 · eléctrico (ORA 03): sin nafta, la batería llega a 0 % y necesita el cargador de pared;
     - mapa plano con los Puntos E de EPEC y el viaje Córdoba → Cosquín → La Falda;
     - 3 · híbrido (H6 PRO HEV): carga al frenar y con el motor, «nunca se acaba»;
     - lo honesto: el ORA 03 parado con balizas frente a un cartel de ruta;
     - el vendedor, el botón y los 3 autos que vuelven a los carriles (loop).
   - **Técnica:**
     - es el motor del reel de leads (`leads-km`), copiado en `scratchpad/d29`;
     - las anclas de cada escena están en `tools/anclas.py`;
     - el Eado sale de `asesor2/assets`;
     - el mapa sale de `tools/recursos.py`: relieve del mapa vivo, rutas OSRM y pueblos en sus coordenadas.
   - **Datos:** Puntos E de EPEC según Córdoba Interior Informa (08/09/2026): Córdoba (11), La Calera, Villa Allende, Río Ceballos, Carlos Paz, Cosquín, La Falda y Alta Gracia, entre otros; «de acceso gratuito por el momento». Jesús María, Villa General Belgrano y Mina Clavero no figuran.
   - **Lecciones:**
     - Con la voz a ×1,15, el guion del calendario dura unos 34 s, no ~60. Se deja así.
     - En una transición, dos autos no se cruzan: el que se va sale antes de que entre el otro, sobre todo si salen y entran por el mismo lado.
     - En Anton, las comillas «» se ven como «<<»: en los subtítulos van sin comillas.
     - El mapa tiene que terminar arriba de ~1290 px, porque más abajo empieza la franja de los subtítulos.
     - El nombre del auto al final de cada parte va como etiqueta debajo del auto, para que no choque con el título de la parte siguiente.
     - `voz.py` sincroniza solo la voz de ElevenLabs. La línea del vendedor se coloca 0,45 s después de la última palabra y se ajusta cuando llega su clip.
     - Sonidos reales de arranque en Mixkit: 1566 «Car engine start» (pico a 0,37 s) y 1541 «Short car ignition» (pico a 0,82 s).
     - El control de calidad marcó congelados de 0,4–0,5 s en la escena del auto parado, aunque el control de 0,3 s daba bien: las balizas y las palabras del subtítulo cambian muy poco de la imagen. Se arregló con un acercamiento lento y parejo de toda la escena (6 %: fondo, auto y cartel juntos), no solo del auto, porque si crece solo el auto parece que se mueve. Además, el aviso «0 %» late en rojo en «eléctrico» y en «quedar». Con un acercamiento que frena al final, el congelado se pasaba al final de la escena.
     - Con ese acercamiento, la cola del ORA 03 se metía debajo de los botones de Instagram. En esa escena el auto va de 740 px, centrado en x 530, así la baliza de atrás queda antes de x 900.
     - **Con la voz del dueño (30/11):** el MP3 se llamaba «…pvc_s50_sim75_v4», o sea estabilidad 50 y similitud 75: los ajustes de ElevenLabs cambian, así que no darlos por fijos. Acelerada ×1,15, dura 31,5 s y el video, 34,7 s.
     - La voz real alarga algunas palabras («Nunca» duró 0,6 s; «necesitás» y «sierras», más de 0,4 s), así que el control de 0,3 s marca huecos que la estimación no tenía. Se cubrieron con cosas que explican: el aviso de batería late (rojo si está vacía, celeste si no se acaba), los Puntos E aparecen desde «sierras» y «Nunca se acaba» lleva su subrayado.
     - **Mezcla:** el ducking (sidechaincompress) termina cuando termina la voz y se lleva la música con él: después de la última palabra quedaba solo con los efectos. La voz se alarga con silencio hasta el final (`apad=whole_dur`) antes de usarla para el ducking. Vale para todas las mezclas con voz.
     - El render final a 60 fps espera al clip del vendedor, porque sus palabras marcan los subtítulos y los tiempos del cierre. Mientras tanto se entrega una vista previa a 30 fps con la voz, así no se renderiza dos veces.

### Grabados con vendedores (PDFs de guiones, estructura de la curva de atención)
- **MOF: 20 ideas**, cada una con 3 variantes de gancho, guion por tiempos, texto en pantalla, toma y CTA:
  1. La cuenta de la nafta (Eado Plus).
  2. ¿Enchufe o nafta? ORA 03 vs ORA 05 HEV (**dos vendedores discutiendo, uno con cada auto**; veredicto "depende de tu vida: ciudad + cochera → 03; ruta o sin cargador → 05").
  3. Híbrido, enchufable o eléctrico en 30 s.
  4. El mito "me quedo sin batería en la ruta" (Deepal S05).
  5. ¿Necesito instalar algo en mi casa? (Eado).
  6. ¿Cuánto dura la batería?
  7. Tres cosas del Eado Plus que nadie prueba en el salón.
  8. Una SUV que no te obliga a elegir (Deepal).
  9. ¿Un híbrido lento? Adiviná el 0 a 100 (ORA 05 HEV).
  10. Este sedán es más largo que esta SUV (Eado vs Deepal).
  11. Calculá cuánto te cuesta cada kilómetro.
  12. Soy vendedor: haceme estas 3 preguntas.
  13. No te compres un eléctrico si… (ORA 03).
  14. "¿Auto chino? ¿Y si se rompe?" (garantía y service en el concesionario).
  15. Lo que ve este auto que vos no ves (ADAS, sin demostraciones peligrosas).
  16. La cuota más baja no siempre es la más barata.
  17. Un día entero sin nafta (con números reales).
  18. "Entrega inmediata": qué significa de verdad.
  19. Este auto no tiene caño de escape (ORA 03).
  20. Respondo tus comentarios.
- **PDF "Valparaiso Motors – 4 videos":**
  - Eado "La cuenta de la nafta".
  - ORA 03 vs ORA 05 HEV.
  - ORA 03 solo, "Este auto no tiene caño de escape": en el s 12, "si no tenés cochera, no es para vos". Esa sinceridad da credibilidad.
  - Haval H7, "La SUV que ve a través del piso": dice el consumo de frente.

  El concesionario aparece **solo en el cierre**, dicho por el vendedor y con el logo chico.
- **CS55 Plus PHEV · 5 guiones con vuelta de tuerca (nov. 2026), en el orden para publicar:**
  1. "El lugar imposible" (COCHERA): un lugar donde no se abren las puertas; se baja y la estaciona con el estacionamiento remoto.
  2. "Tu cuñado en el asado" (CUÑADO): tres frases del cuñado y cómo contestarlas; la cuarta es el precio y la contesta el vendedor.
  3. "Sin batería, a propósito" (BATERÍA): salen con la batería casi vacía para ver cómo arranca el 1.5.
  4. "No te leo la ficha" (FICHA): la tira hecha un avioncito y muestra lo que la ficha no cuenta.
  5. "El silencio, medido" (SILENCIO): mide el ruido con una app de decibeles.
- **Guía de grabación:** vertical 4K 9:16, micrófono corbatero, buena luz y estabilizador.
  - Grabar los **3 ganchos** seguidos, 3 tomas de cada uno. El resto, una vez.
  - **Bloquear palabra por palabra solo el gancho y el CTA.** El medio se dice con palabras propias, siguiendo los puntos.

### Carruseles (Eado Plus, 10 placas)
- **Estilo "focus"** (de referencias del dueño): todo en blanco y negro, con un recuadro a color que muestra el detalle.
  - Versión con **fondo de Córdoba desenfocado**, borroso y **sin efecto de movimiento**: Catedral, Cabildo, Av. Hipólito Yrigoyen.
  - Versión **estudio blanco**.
  - El dueño pidió **sacar la palabra "focus"**.
- **Placas:**
  1. Portada.
  2. Llantas 18": solo dice "Bitono".
  3. Tapa de carga: 18,4 kWh, 132 km NEDC.
  4. Largo y entre ejes.
  5. Pantallas.
  6. Asistencias.
  7. Cuero y butaca eléctrica.
  8. Motor y 995 km.
  9. Garantía.
  10. CTA con logo y "comentá EADO".
- **Portada para todo público** (no solo fanáticos de autos), 3 versiones:
  - "¿Y si vas a trabajar **SIN CARGAR NAFTA**?" (recomendada);
  - "HASTA **132 KM** POR DÍA SIN NAFTA";
  - "este sedán **SE ENCHUFA**".
- Sobre fondo gris, el bordó como **placa de fondo con letras blancas** (texto bordó solo no se lee).

### Carrusel ORA 03 «Tu auto se carga como tu celular» (8 placas, 20/11/2026)
- **Idea:** cada placa es una pantalla del celular, de las 7:30 a las 7:36 de un lunes. El que no sabe de autos reconoce su teléfono y sigue pasando. Las fotos y los datos son todos oficiales de GWM Argentina.
- **Placas:**
  1. Pantalla bloqueada (portada): la notificación «Cargado al 100 % mientras dormías. Tenés 310 km listos para hoy, sin pasar por la estación de servicio», sobre la foto oficial verde.
  2. Cargando: un anillo al 80 % y dos tarjetas, en casa (15→80 % en 5,5 h) y carga rápida (10→80 % en 40 min).
  3. Almacenamiento: 858 L, con una línea que sale del portón y una barra como la de memoria del celular (282 L + 576 L). Abajo, largo, ancho y entre ejes.
  4. Seguridad: «Todo activado», con interruptores bordó. Una línea sale del frente y otra del espejo (cámara 360°).
  5. Por dentro: el tablero con «2 pantallas de 10,25"», las butacas de cuero y una lista de equipamiento.
  6. Fondo de pantalla: los colores, como si eligieras el fondo del teléfono. Desde el 20/11 van blanco, rojo, azul con techo blanco y verde claro (pedido del dueño); el verde, sin nombre (21/11). El nombre de cada color va centrado, con su punto adelante.
  7. Salud de la batería: recién acá va el nombre del auto. Rayos X con líneas que salen de la batería y del motor, «8 AÑOS» y la garantía del auto.
  8. Chat con Valparaiso Motors: la foto del auto, «Comentá ORA», la barra de comentario con «ORA», el botón «Pedinos precio y financiación» y el logo.
- **Técnica:**
  - un HTML con las 8 placas de 1080x1350 una al lado de la otra;
  - Playwright saca cada placa a 2x y se achica a JPG 1080x1350;
  - la mejor calidad sale de las fotos de la capacitación y de la ficha (PDF): `pdfimages` y la carpeta `ppt/media` del pptx.
- **Lecciones:**
  - La fuente Inter (subconjunto latino) no trae la flecha «→»: sale chica y baja. Dibujarla en SVG.
  - Los recortes traen la sombra del piso y se corta en seco en el borde de la imagen. Apagarla hacia los bordes sin tocar el auto.
  - El desenfoque de fondo (backdrop-filter) sobre un fondo liso deja bloques tenues en el render: ahí van tarjetas sin desenfoque, y el desenfoque solo sobre fotos.
  - En Anton, la tilde de la Ñ («AÑOS») sube unos 30 px por encima de la caja: dejar margen con lo que está arriba.
  - Cada número, contra la ficha: «5 plazas» no estaba, y «11 kW» con «5,5 h» no van juntos.
  - Palabra clave corta (ORA): en ManyChat, la regla va como palabra exacta, porque «ahora» contiene «ora».
- **Versión animada (20/11/2026, pedido del dueño):** «cambiá el interior al color más simple, animá la placa de los colores y animá lo que quede bien».
  - Cada placa pasa a ser un video de 6 a 8 s (1080x1350, 30 fps, sin sonido) que vuelve a empezar solo. Se suben los 8 en orden, como un carrusel común.
  - **Interior:** la foto negra de la capacitación (con detalles rojos), recortada para que no se vea el borde del techo. Se puso «verificar» que sea el interior de las unidades que venden (la capacitación muestra las versiones SKIN, SR y GT).
  - **Qué se mueve:**
    1. El reloj pasa de 7:29 a 7:30 y un brillo recorre «Deslizá para desbloquear».
    2. El anillo se carga del 15 al 80 % con el número contando.
    3. 282 L y después 858 L, con la barra que se llena en dos partes.
    4. Los interruptores se prenden uno por uno y el radar manda ondas.
    5. La foto del interior se acerca hacia las pantallas.
    6. El auto cambia de color detrás de una línea de luz (blanco, rojo, azul con techo blanco y verde claro) y el marco bordó viaja de tarjeta en tarjeta.
    7. Una banda de energía recorre la batería y el 8 gira como un rodillo.
    8. El chat se escribe solo.
  - **Técnica:** un proyecto de HyperFrames con las 8 escenas una detrás de la otra (51 s), un solo render (1 min 34 s para los 51 s a 1080x1350, 30 fps) y ffmpeg corta cada placa. Todas las animaciones van con `fromTo` e `immediateRender: false`, y los estados iniciales con `gsap.set`, porque varias animaciones tocan la misma propiedad.
  - **Lecciones:**
    - Cambio de color: las 5 fotos de la ficha tienen exactamente el mismo encuadre. Con `mix-blend-mode: multiply` sobre fondo claro y dos `clip-path` complementarios (el color viejo y el nuevo nunca se pisan), se ve como pintura que cambia.
    - Reflejo de luz sobre la carrocería: la máscara toma solo la pintura (alfa alto y luminancia alta). Con el alfa del recorte, el reflejo pasaba por la sombra negra del piso, que el recorte trae sólida. Sobre un auto blanco no se ve: ahí no va.
    - El vidrio de la notificación sobre una foto que se mueve: una copia desenfocada de la foto adentro de la tarjeta, con el mismo movimiento (sin backdrop-filter).
    - Contadores con `textContent` y `snap`, sin funciones que se llamen en cada cuadro. Rodillos de números: una tira con `overflow: hidden` y una máscara que suaviza los bordes.
- **Portada nueva (20/11/2026, «mejorá la portada, que es lo más importante»):**
  - Antes: el reloj era lo más grande y no decía nada, el gancho quedaba chico en la notificación y el auto ocupaba la mitad de abajo.
  - Ahora: la foto oficial más cerca, con el auto casi de lado a lado (960 px). El auto queda **delante del reloj**, como el efecto de profundidad de los fondos del iPhone. Abajo va una tarjeta de carga con «100 %» enorme, «Cargado mientras dormías», la barra llena en celeste y «310 km listos para hoy, sin cargar nafta».
  - Movimiento: el auto y el fondo se mueven apenas y el reloj queda quieto (profundidad). Además, el reloj pasa de 7:29 a 7:30, las luces del auto titilan dos veces como al destrabarlo y la barra brilla.
  - **Lecciones:**
    - BiRefNet anda sin instalar rembg: el modelo está en `~/.u2net/birefnet-general.onnx` y se corre con onnxruntime (entrada 1024x1024 normalizada con media y desvío de ImageNet, salida con sigmoide). Recorta el auto sin la sombra del piso, mejor que los recortes viejos.
    - Para agrandar el auto, la foto no alcanzaba abajo: se completó con un espejo desenfocado y oscuro, tapado por la tarjeta y la letra chica.
    - Con el auto delante del reloj asoman pedacitos de los números (el punto de abajo de los dos puntos, la punta del «3») que parecen una antena. Revisarlo con zoom en varios momentos, porque el fondo se mueve, y bajar el reloj hasta que no asome nada (quedó en top 214 px con letra de 300 px).
    - Un reflejo de luz sobre pintura oscura (el verde) parece niebla: se sacó.
- **Portada v3 (20/11/2026, «cambiá la placa por completo, que sea un hook, con el auto blanco»):**
  - La pantalla bloqueada no era un gancho: lo más grande era el reloj. Ahora el gancho escrito es lo más grande: «¿Y SI NUNCA MÁS CARGÁS NAFTA?» en Anton de 136 px, con «NUNCA MÁS» en una placa #c42c46, sobre fondo oscuro.
  - Debajo, el auto blanco (foto oficial de estudio) delante de una **batería de celular gigante, cargada**: adelanta la respuesta sin decirla («se carga como tu celular» recién aparece en la placa 2).
  - Se probaron 3 portadas lado a lado antes de animar: batería gigante, estudio con luz y fondo bordó. Ganó la batería: es la que más frena el dedo y la que conecta con el resto del carrusel.
  - Movimiento: una franja de luz recorre la batería, el rayo late, las luces del auto titilan dos veces y un brillo pasa por «NUNCA MÁS». El primer cuadro ya muestra todo.
  - La foto del chat (placa 8) también pasó al auto blanco.
  - **Lecciones:**
    - Fotos alineadas del mismo auto en distintos colores: restándolas salen máscaras exactas. Azul menos azul/negro da el techo, los parantes y los espejos; blanco menos rojo da la pintura. Con eso se arma un bitono que no tiene foto (el techo del blanco sobre el azul) o un color claro (el blanco teñido con el tono de una foto real, sin tocar los brillos).
    - Comparar siempre con la foto del dueño: el azul oficial se veía petróleo, y hubo que correrle el tono unos 13° hacia el azul marino.
    - La patente de las fotos de estudio dice «ORA 03»: en las placas que van antes de la revelación del nombre, dejarla lisa (degradé de metal sacado de la misma patente, sin ruido, porque el ruido se ve como un pixelado).
    - Sobre fondo oscuro, las ruedas del auto se pierden: un charco de luz suave en el piso las despega.
    - Pasar una foto celeste a blanco (placas 2 y 3, de costado y de atrás, que solo existen en celeste): máscara de la pintura por tono (165–240°), saturación (más de 0,1) y brillo; el brillo se lleva a 0,58–0,98 y se le da el tono frío del blanco oficial. Se ve real y conserva las luces y sombras. Desde ahí, todo el carrusel muestra el auto blanco, salvo la placa de colores.
    - Las patentes «ORA 03» quedaron lisas en las placas 1, 3, 4 y 6, antes de la revelación del nombre.
    - En esta sesión, `rm` con comodines en rutas relativas lo bloquea el control de seguridad: usar carpetas nuevas para cada prueba en lugar de borrar.
- **Portada v4 (22/11/2026, «mejorá la portada»):** el gancho y la idea se mantienen; se subió la terminación, que se veía plana.
  - Batería con profundidad: relleno azul intenso con degradé vertical, brillo arriba, sombra interna y una franja de vidrio. El borde, con degradé de crema a gris cálido y un resplandor azul.
  - **«⚡ 100 %» grande adentro de la batería** (Anton de 108 px): la metáfora del celular se entiende de un vistazo, sin leer nada más.
  - El auto, un poco más chico (1090 px) para que entre el «100 %» arriba del techo, iluminado desde atrás por la batería.
  - Piso brillante con un charco de luz azul y el reflejo del auto; viñeta y grano fino; «Deslizá» en un botón con borde; la placa de «NUNCA MÁS» con degradé y resplandor.
  - **Lecciones:**
    - Sobre un auto blanco, una luz de contorno por dentro de la silueta no se ve. Tiene que ir por fuera (halo) y solo donde la fuente de luz está detrás (acá, dentro del rectángulo de la batería). Donde el auto está sobre el fondo oscuro, el halo parece el borde de una calcomanía.
    - El grano va como imagen fija (ruido con semilla fija), con `mix-blend-mode: overlay` al 7 %: textura sin escalones en los degradés, y el render sigue siendo determinista.
- **Portada v5 (23/11/2026, «cambiala por completo, difiere el estilo a las otras placas»):** la portada de la batería gigante parecía de otra publicación. Ahora es una pantalla del celular, como las otras 7.
  - Barra de estado a las 7:29, «Buenos días · Lunes» y el gancho como título de app: «¿Y si nunca más cargás nafta?» en Inter Black de 106 px, con «nunca más» en #df3b56. Sigue siendo lo más grande de la placa.
  - Abajo, el widget «Mi auto»: el auto blanco sale por arriba del recuadro (profundidad), con «⚡ 100 %» y «310 km» en Anton y la barra de carga llena en celeste.
  - Movimiento: la barra brilla, el rayo late, las luces del auto titilan dos veces y la isla del celular se abre con «Cargado al 100 % mientras dormías» y se vuelve a cerrar. El último cuadro es igual al primero.
  - **Lecciones:**
    - En un carrusel, la portada usa el mismo sistema que las placas que siguen (barra de estado, encabezado, tarjetas y tipografías). El gancho se destaca por tamaño y color, no por un estilo distinto: si cambia el estilo, al deslizar parece otra publicación.
    - La isla abierta tapaba a medias el encabezado y dejaba asomar el reloj y la batería por sus esquinas redondeadas. Se bajó el encabezado de la portada a 142 px (en las otras placas está en 118), la isla abierta mide 92 px de alto y la barra de estado se esconde mientras la isla está abierta, como en el celular.
- **Portada v6, la que quedó (23/11/2026, «demasiado texto, tiene que ser más limpio»):** mismo estilo de pantalla de celular, con tres cosas nada más.
  - Quedan la barra de estado (7:29), la pregunta en Inter Black de 118 px («nunca más» en #df3b56), el auto blanco grande sobre un charco de luz y una batería de celular llena con «⚡ 100 %» (celeste, como el anillo de la placa 2). Abajo, solo «Imagen ilustrativa.» y «Deslizá».
  - Se sacaron «Buenos días · Lunes», la bajada, la etiqueta «Mi auto», «310 km» (ya está en la placa 2, con su letra chica), la isla con el aviso y la letra chica larga.
  - Movimiento: un brillo recorre la batería, el rayo late, las luces del auto titilan dos veces y la flecha de «Deslizá» empuja. El último cuadro es igual al primero.
  - **Lección:** en la portada, tres cosas como máximo: la pregunta, el auto y un símbolo que adelanta la respuesta. Un dato que se saca de la portada se lleva su letra chica y queda en la placa que lo explica.

### Calendario de contenidos (27/11/2026 al 28/02/2027)
- El dueño lo pasó en Excel («Calendario_Valparaiso_Motors.xlsx») y en PDF para leer. Cada fila es un día: qué se publica, el guion completo, lo que se pega al publicar, lo que se confirma antes, qué se graba y qué se edita.
- La inauguración del local nuevo está puesta el sábado 19/12 (noche VIP el viernes 18). Si cambia, se corren juntas las filas marcadas «Inauguración».
- Una palabra clave por publicación (TIPO, PAPELES, LUZ, EADO…): la lista está en la fila del 28/11.
- Cuando el dueño pide «un carrusel del calendario» o «un video faceless del calendario», es la pieza que el calendario tiene programada con ese formato (el guion ya está aprobado): se respeta el texto y se arma. El faceless es el D29 («Aparece: Sin personas»); D06 y E27 tienen una versión animada opcional con la voz del vendedor.

### Carrusel [CAR1] «¿Cuál se enchufa y cuál no?» (30/11/2026, del calendario)
- 10 placas de 1080x1350, fondo papel, Inter Black (grande, 90–110 px) e Inter SemiBold (44 px), letra chica de 28 px, «Deslizá» en todas menos la última y el logo solo en la última. Palabra clave TIPO.
- Los 8 autos del salón en 3 grupos: se enchufan y también usan nafta (Eado Plus, CS55 Plus, Deepal S05), nunca se enchufan (H6 PRO HEV, ORA 05, Jolion HEV) y solo enchufe (ORA 03, JMEV Easy 3). La placa 8 dice cuál conviene según la cochera y el uso.
- **Fotos:** el calendario pedía fotos propias de 3/4 de frente. Solo había del Eado (Drive, carpeta «Salón»); los otros 7 van con fotos oficiales:
  - GWM Argentina: `h6prohev-version2.png`, `jolionhev-<color>.webp` (4096 px), `ora-5-img8.jpg` y `ora3-blanco.png`;
  - Changan: la CS55 de `Copia de Q05_001.jpg` (Drive);
  - Deepal: la imagen de la ficha técnica de deepal.com.ar/s05/DEEPAL-FT.pdf;
  - JMEV: la foto de lanzamiento (Autocosmos).
  - Si el salón saca fotos propias de los 7, se cambian.
- **Lecciones:**
  - Las fotos oficiales de 3/4 miran para lados distintos. No se espejan (las letras de los carteles quedarían al revés): los que miran a la derecha van a la izquierda y los que miran a la izquierda, a la derecha, enfrentados. En una fila, el de afuera va adelante y tapa la cola del de adentro.
  - Una sombra ovalada pareja hace flotar a los autos de 3/4, porque la rueda de atrás está más arriba en la foto. Cada auto lleva su propia sombra, sacada del borde de abajo de su silueta (ruedas y zócalos), desenfocada.
  - Los carteles con el nombre del modelo en la patente («A05», «HAVAL H6 PRO HEV», «DEEPAL S05») se borran: se marcan los píxeles que se apartan del tono del cartel y se rellenan por difusión desde los vecinos, sin ruido.
  - Ocho autos en la portada: tres filas (3, 3 y 2, una por grupo, sin decir cuál es cuál) llenan mejor el espacio que dos filas de 4, donde los autos quedan chicos.
  - Las fotos oficiales de estudio de GWM traen la sombra del piso pegada. Se vuelven a recortar con BiRefNet sobre fondo blanco para que todos los autos lleven la misma sombra.

---

## 7. Cómo se producen los videos (pipeline técnico)

> Funciona en **Claude Code** (terminal o claude.ai/code), con Node, Python y ffmpeg. En el chat común de claude.ai no se pueden renderizar videos así: ahí se pueden hacer guiones, descripciones y estrategia.

1. **Guion** → revisarlo cada 3 s y con la curva de atención. Entregar el texto limpio para ElevenLabs.
2. **Voz:** el dueño la graba en ElevenLabs (voz "Tomas – Argentina / Uruguaya"). Por el nombre de sus archivos usa velocidad 0,89, estabilidad 34 y similitud 81; confirmalo con él. Después:
   - acelerarla a ×1,15–1,20 sin cambiar el tono (ffmpeg `rubberband=tempo=1.2:pitchq=quality:formant=preserved`);
   - transcribirla con tiempos por palabra (`npx hyperframes transcribe`, whisper). Pasarle `--timeout 1200000`: con la CPU ocupada (por ejemplo, durante un render), el tiempo límite automático corta la transcripción a la mitad;
   - sincronizar cada animación a su palabra;
   - **subtítulos:** alinear el texto del guion con las palabras de Whisper (difflib en Python, así los subtítulos muestran el texto correcto aunque Whisper oiga otra cosa), armar páginas de 1 a 4 palabras y hasta 20 letras, y dibujarlas en la capa de arriba con la palabra activa resaltada.
3. **Composición:** **HyperFrames** (`npx --yes hyperframes@0.8.164`). Es HTML + GSAP con una sola línea de tiempo pausada, determinista (sin `Math.random`). Se usa también Three.js para 3D.
   - Comandos: `check`, `snapshot --at t1,t2…` (revisar cuadros), `render -o salida.mp4`.
   - 1080x1920 a 60 fps, con el contenedor de zona segura.
4. **Imágenes de autos:** recorte de fondo con **rembg (BiRefNet)**, una imagen por vez. Para dibujos de líneas, bordes Canny engrosados en color tinta, agregando los pasarruedas. Fotos propias del concesionario > fotos de internet (a las de internet, tapar patentes).
5. **Audio (nov. 2026):** efectos y música **reales**, de Mixkit, Freesound CC0, Kenney CC0 o `media-use`.
   - Cada efecto, nivelado al mismo pico.
   - La música, nivelada por volumen promedio (RMS), en loop si hace falta y con *ducking*: ~8 dB debajo de la voz entre frases y 8 dB más mientras habla, con −7 dB extra en los congelados (nunca silencio).
   - Mezcla final normalizada a **−14 LUFS / −1 dBTP**.
   - Créditos de cada sonido en un archivo aparte.
   - Pausas en diagramas complejos: congelar la imagen del fondo, seguir moviendo lo de adentro y meter el mismo silencio en la voz y los efectos.
6. **Revisión:** capturas de todas las escenas con las zonas seguras marcadas en rojo. Ningún texto, auto ni CTA dentro de ellas.
   - Además (nov. 2026): verificar que ningún hueco sin evento pase de 0,3 s.
   - Verificar que el titular se vea en el cuadro 0.
   - Verificar que ninguna página de subtítulos se salga de la pantalla.
   - Revisar uno mismo la hoja de cuadros con todas las reglas antes del render final.
7. **Entrega:** video completo + **liviano** (`ffmpeg -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 192k -movflags +faststart`), guion de voz, descripción con 5 hashtags y comentario fijado.
8. **Skills que sirvieron:**
   - `hyperframes`, `hyperframes-animation`, `hyperframes-creative`, `media-use` (video);
   - `ugc-ad-scripts` (guiones con vendedores: gancho en 3 partes = frase + texto en pantalla + imagen de apertura, 3–5 variantes de gancho, un solo CTA, nunca inventar testimonios), `ad-hook-analyzer`, `ad-creative-brief`, `copywriting`, `marketing-psychology`, `sales-objection-handling`;
   - `motion-art-direction` (definir un solo lenguaje de movimiento por pieza);
   - `pdf` (PDFs de guiones).
   - **Revisadas en noviembre (registro skills.sh):**
     - `short-form-video` y `caption-animation` (iart-ai);
     - `sound-effects` y `explainer-high-energy` (barty-bart);
     - `review-animations` (Emil Kowalski);
     - `short-video-scripter` (aaron-he-zhu).

     De ahí salen las reglas de retención, calidad, subtítulos y sonido de la sección 4. El sistema de permisos bloqueó instalar skills externas, así que las reglas quedaron escritas a mano en este archivo.

---

## 8. Skill lemo-opuscar (la última skill que pidió el dueño)

**Qué es:** una biblioteca abierta (licencia MIT) de **66 estilos de "película hecha en código"**: cada estilo trae su guía y una película de ejemplo, sin modelos de video ni stock. Repositorio: **github.com/lemomo-ai/lemo-opuscar**. El dueño la pidió para **destacarse por calidad de motion design** (fondos, animaciones, transiciones y tipografía), porque mucha gente está copiando su formato.

**Estado:** en la sesión anterior se descargó y se revisó: no hace nada raro, solo instala librerías de Node y Python. Pero **el sistema de permisos de ese entorno bloqueó instalarla** ("código externo"), así que **no se llegó a usar**. Se leyeron sus guías de estilo **Telestrator** (análisis deportivo de TV) y **Dark Keynote**, y se aplicaron ideas a mano: congelado con flash, cortina de transición, anillos bajo los pies, tarjetas con barra de color y tipografía condensada.

**Cómo instalarla (Claude Code, en tu terminal):**
```sh
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```
- Después escribí `/lemo-opuscar:lemo-opuscar` sin nada más: te pregunta idioma y qué querés hacer.
- La primera vez descarga guías, herramientas y estilos a `~/lemo-opuscar` (tarda unos minutos).
- **Necesita:** Node 20+, ffmpeg 7+ (Ubuntu 24.04 trae 6.1, que no alcanza) y Python 3.11+.
- **Actualizar:** `claude plugin marketplace update lemolab && claude plugin update lemo-opuscar@lemolab`
- **Desinstalar:** `claude plugin uninstall lemo-opuscar@lemolab` y borrar `~/lemo-opuscar`.
- En el chat común de claude.ai no funciona bien: necesita terminal, Node y ffmpeg, y descargar el repositorio de GitHub.

**Cómo pedirle un video:** nombrá el estilo y el tema. Por ejemplo: *"Hacé un reel vertical de 40 s en estilo **teardown** del Changan Eado Plus mostrando cómo funciona el híbrido enchufable, con mi voz de ElevenLabs y la paleta de Valparaiso (bordó #801628, tinta #151415)."*
- Pregunta una vez, al principio, lo que no puede decidir y si tenés voz, música o material propio.
- Ofrece mostrarte un storyboard antes. Decile que sí la primera vez.
- Ojo: muchas guías son **16:9**. Pedí **9:16 (1080x1920)** y las **zonas seguras de Reels**.

**Estilos que mejor le sirven a un concesionario:**
| Estilo (slug) | Para qué |
|---|---|
| `teardown` – Exploded Teardown | Auto "desarmado": batería, motores, cómo funciona un PHEV/HEV. |
| `glass-product` – Glass Product Render | Presentación premium de un modelo nuevo. |
| `dark-keynote` – Dark Tech Keynote | Lanzamientos estilo presentación tecnológica: un número gigante por pantalla. |
| `blueprint` – Blueprint | Plano técnico del auto, medidas y entre ejes (sigue la línea del auto dibujado en líneas). |
| `white-model` – Projection on White Model | Maqueta blanca con datos proyectados (autonomía, recorridos). |
| `iso-infographic` – Isometric Infographic | Procesos: cómo se carga en casa, cómo es la entrega, cómo funciona un crédito. |
| `dataviz` / `data-physical` | Comparar costos (nafta vs electricidad, CFT de créditos). |
| `swiss-motion` | Tipografía en movimiento limpia para placas de financiación animadas. |
| `game-show` / `countdown` | Ganchos de juego ("adiviná el 0 a 100", cuenta regresiva de una promo). |

**Texto de la skill (SKILL.md, tal cual el repositorio, licencia MIT):**
```markdown
---
name: lemo-opuscar
description: Direct and produce a short film made entirely in code, in one of the styles of the Lemo-Opuscar library (e.g. Impasto Oil Painting 油画厚涂, Watercolor Brush 水彩笔刷, Ukiyo-e 浮世绘, Satellite Briefing 卫星简报, Exploded Teardown 产品拆解). Use when the user asks for a video, film, short, promo, explainer or animation (视频、短片、动画、宣传片) in a named style, including explainers built from real material such as satellite imagery, laser scans, CAD files or archive scans (数据解说、科普、产品拆解), and new films cut from real archive footage and documents (剪辑与纪实, e.g. 用档案影像剪一支新闻片); when they want a film about their own topic and haven't chosen a style (help them choose); when they want to change a style into their own, make their own style from a blank page, or use a style they saved (改风格、从空白开始、我的风格); when they start the skill without saying what they want; or when they ask which film styles there are. Not for plain editing, trimming or converting the user's existing video files.
---

# Lemo-Opuscar

The styles, guides and tools live in the Lemo-Opuscar library (github.com/lemomo-ai/lemo-opuscar). This skill fetches it and hands you over to it.

1. **Get the library.** Run `sh "<skill base directory>/scripts/setup.sh"`. It clones or updates the library (default `~/lemo-opuscar`; a clone the user is standing in is used as it is) and prints `LIB=<path>` on its last line.
2. **Install the core tools early.** Start `sh "<skill base directory>/scripts/setup.sh" deps` right away, in the background if you can: it takes a few minutes the first time. Add `deps voice` or `deps music` later, only if the film needs them (`$LIB/TECHNIQUE.md` §1). Report missing system tools (Node, ffmpeg, Python) in your one round of questions; don't install system software yourself. Packages a style needs (its `STYLE.md` lists them) you install yourself, into the project folder.
3. **Follow the library.** Read `$LIB/AGENTS.md` and do what it says, starting with **Start** (the user's own styles in `~/lemo-my-styles/`; when they started the skill without writing anything, the language question first, then the ways in): finding the style or making their own, the one round of questions, the treatment, production and delivery.

What changes in skill mode:

| | |
|---|---|
| Project folder | `<name>/` in the folder the user started from (lowercase letters, digits, hyphens; avoid `#` and `?` in the path). Wherever the guides say `films/<name>/`, read this folder |
| Running tools | from `$LIB`, with the project's absolute path: `cd "$LIB" && node core/render/still.mjs "<project>" 1.5 3` |
| Library files in pages | absolute URLs: `/core/lib.js`, `/node_modules/three/…` (the project is served at `/@film/`) |
| Library files in scripts and `build.sh` | `$LIB/…`, with `LIB=<path>` at the top of `build.sh`; never `../..` |
| Demo source | not downloaded. `sh "<skill base directory>/scripts/setup.sh" demo <slug>`, only after your `TREATMENT.md` is written, to read its techniques; it is not meant to be rendered. An Edit & Documentary style is the exception: fetch it before the treatment to use the material tools its `STYLE.md` names in `demo/tools/` (`$LIB/AGENTS.md`, "Treatment first") |

Deliver what `$LIB/DIRECTOR.md` §11 lists, in the project folder, and tell the user where it is.
```
> Este SKILL.md solo no alcanza: depende de `scripts/setup.sh` y de la biblioteca de GitHub. Instalala con los comandos de arriba, no copiando este texto.

---

## 9. Próximos pasos sugeridos

1. **Probar el gancho de créditos** con reels de prueba (versión "La cuota más baja…" vs versión "Prendario, UVA… Fijate al final"). Medir retención a 3 s y mensajes, no solo vistas.
2. **Placas de financiación por modelo** en carrusel + versión animada de 6–8 s, con promoción local en Córdoba y objetivo de mensajes.
3. **Grabar los guiones MOF con vendedores**, empezando por el Eado ("La cuenta de la nafta") y el debate ORA 03 vs ORA 05 HEV.
4. **Respuesta automática por DM** con palabra clave por video, para medir qué contenido trae compradores.
5. **Usar lemo-opuscar** (estilo `teardown` o `blueprint`) para el próximo educativo del Eado Plus. Así se diferencia en calidad de los que copian el formato.
6. **Confirmar datos vigentes** (precios, promos, potencia de la H7, cómo se presentan para Changan; la garantía del ORA 03 ya está confirmada en la ficha oficial) antes de cada publicación.
7. **Próximo reel con las reglas nuevas:** algo cada 0,3 s, subtítulos palabra por palabra, sonido real y una promesa que se paga al final. Comparar su gráfica de retención con la de los anteriores (sobre todo la caída del segundo 5 al final).

---

## 10. De un viral a un sistema (nov. 2026)

> Pedido del dueño: "la plantilla es para que la tengas en cuenta para siempre". Se aplicó primero a la CS55 Plus PHEV: 5 guiones para vendedor, cada uno con una vuelta de tuerca, con puntaje y plan de lanzamiento (sección 6). Si el guion lo graba un vendedor, valen además las reglas de la sección 2 ("Guiones para vendedor").

### Método: 8 pasos para cualquier viral, propio o ajeno
1. **Autopsia del gancho:** qué frenó el dedo y de qué tipo es (curiosidad, contraria, número, estatus o miedo), y por qué le sirvió a ese público.
2. **Mapa de la estructura:** a cada línea, su función (gancho, tensión, prueba, lista, pago o CTA), con su largo y dónde se para el ojo.
3. **Copiable o suerte:** se copian la estructura, el tipo de gancho, el formato y el pago. No se copian el momento, el tamaño de la cuenta ni el público que ya tenía.
4. **Plantilla:** lo específico pasa a [ESPACIOS], con el mismo ritmo y la misma cantidad de líneas.
5. **Voz:** la de la cuenta (abajo), no un tono genérico.
6. **5 borradores**, cada uno con un tipo de gancho distinto, en el formato de la plataforma.
7. **Puntaje** de 1 a 10 en gancho, claridad, voz y ganas de guardarlo. Se elige cuál va primero y por qué.
8. **Lanzamiento:** el primer comentario (que aporte algo), un solo CTA y qué probar en reels de prueba.
- **Reglas:**
  - Se roba la estructura, nunca las palabras: ninguna frase del original.
  - Lo específico va antes que lo ingenioso.
  - Cada recomendación lleva el porqué, la evidencia, qué probar y el riesgo.

### Plantilla «Elegí un lado» (sale del reel EV/PHEV/HEV, ~150 mil vistas)
13 líneas, de 40 a 60 s, con una barra de progreso arriba (1 · 2 · 3).
1. **Gancho:** pregunta de elección sobre la vida del espectador, con 2 o 3 opciones nombradas. Va escrita grande en el cuadro 0.
2. Lo que las opciones tienen en común.
3. **Pero** [la diferencia que importa].
4. Opción 1 en pocas palabras, con su dato.
5. Cómo funciona o qué le pasa al espectador (una imagen que lo muestra).
6. La consecuencia concreta. El modelo se nombra recién al final del bloque.
7. **Ahora,** [el cambio que lleva a la opción 2].
8. Opción 2, con su beneficio.
9. El caso límite y cómo lo resuelve. El modelo, al final.
10. **¿Y** [la objeción o el caso que falta]?
11. Opción 3: cómo lo resuelve.
12. **Entonces,** la regla simple: cuándo conviene cada una.
13. Vuelta a la pregunta del inicio, ahora con la respuesta "para tu caso", y **un solo CTA comercial** ("Pedinos precio y financiación" + palabra clave).
- **Lo que no se copia del original:** el cierre que solo pedía opinar. Trajo comentarios de todo el país y ningún lead.

### Voz de la cuenta (para escribir los borradores)
- Voseo rioplatense y profesional: "hacé", "fijate", "cargás", "pedinos". Nunca "chicos", "posta", "brutal" ni "increíble".
- Frases cortas, de 6 a 14 palabras, una idea por frase. Los dos puntos explican ("La desventaja: no sabés cuándo te lo dan.").
- Números con unidad y fuente. Si es una cuenta propia, se dice "ejemplo" o "estimado".
- Situaciones del día del espectador: ir a trabajar, la cochera, enchufar a la noche, las sierras el finde.
- Los bloques se unen con "pero", "ahora" y "entonces".
- Emojis y hashtags, solo en la descripción: pocos emojis y 5 hashtags.

---

## 11. Skill cartoon-3d-short (instalada el 18/11/2026)

- **Qué es:** la skill gratuita "claude-animated-shorts" (github.com/mromidev/claude-animated-shorts, licencia MIT). Hace cortos verticales de 55 a 70 s: personajes 2D de dibujo animado en un mundo 3D pintado, con contorno negro, fondo desenfocado, cámaras que se deslizan, voz, música y efectos. Se renderiza con three.js dentro de Remotion, sin generadores de video con IA.
- **19/11/2026, el último pedido del dueño: «que el personaje no sea humano, que sea como el de la skill; también mejorá el guion aburrido».** Reemplaza a la regla del 18/11 de abajo. El personaje de cabeza tipo poroto va, con una historia (reel «Ramiro y sus tres miedos», sección 6). Lo que se mantiene: autos reales, datos con letra chica, tono de concesionario, un solo pedido comercial y nada de signos «?» y «!» flotando.
- **Regla del dueño (18/11/2026, reemplazada el 19/11): es una caja de herramientas, no un estilo.** Vio una prueba de 10 s en dibujo animado (playero con cabeza de poroto, signos «?» y «!») y la rechazó: "demasiado informal y poco profesional". **Nunca hacer videos de Valparaiso con personajes de dibujo animado.** El acabado sigue siendo el de la marca (sección 2): autos recortados de fotos reales, Anton e Inter, bordó, fondo blanco o papel, o #191814.
  - Ese mismo día también rechazó una prueba en **estudio oscuro minimalista** (la camioneta sola, barras de luz y números grandes): "demasiado simple". Quiere piezas ricas, con capas y movimiento, al nivel de los rayos X del C4 o del mapa vivo, no más simples que eso.
  - **19/11/2026: el dueño pidió un personaje serio.** Es un asesor adulto con la remera bordó y el logo, que habla del concesionario y de temas que importan al comprar (reel «3 preguntas antes de firmar», sección 6). Ese personaje sí va. Lo que no va es el dibujo animado informal: cabeza de poroto, signos «?» y «!», chistes.
- **Dónde está:** `.claude/skills/cartoon-3d-short/`.
  - Las imágenes de referencia (`references/frames/` y `references/sheets/`) no se suben al repositorio: son de un canal ajeno y la skill pide no publicarlas ni compartirlas.
  - Para tenerlas en otra sesión, clonar de nuevo el repositorio original.
- **Qué sirve para Valparaiso (las herramientas):**
  - un mundo 3D de verdad con three.js dentro de Remotion, con cámaras que se deslizan y se acercan, desenfoque de fondo, brillo y corrección de color;
  - el guion por partes: gancho con un hecho que parece imposible, situación, escalada, quiebre, "Por suerte… / Por desgracia…", explicación con una analogía de todos los días, consecuencia y vuelta final;
  - el control de calidad cuadro por cuadro (`short_qa.py`: negros, congelados, saltos y volumen) y la revisión de cuadros.
- **Qué no sirve (mandan nuestras reglas):** sus "user rules" son del autor de la skill. Para Valparaiso valen las nuestras:
  - español rioplatense, no inglés;
  - subtítulos palabra por palabra, aunque la skill diga "sin subtítulos";
  - sonido real de Mixkit o Freesound, no sintetizado;
  - la voz de ElevenLabs que graba el dueño;
  - un solo CTA comercial, con palabra clave y letra chica.
- **Autos:** siempre con su forma real. En una escena 3D, el auto es una tarjeta hecha con la foto oficial recortada, nunca un auto dibujado o generado. Como la foto es plana, la cámara se acerca o se desliza de costado, pero no gira alrededor del auto.
- **Necesita:**
  - Node y Remotion, con `@remotion/three`, `@react-three/fiber`, `@react-three/postprocessing`, `postprocessing` y three;
  - Python 3 con numpy y scipy;
  - ffmpeg.
  - Los modelos 3D de Kenney (CC0) son opcionales: si faltan, la skill los saltea.
- **Ojo con el disco:** cada render de Remotion copia la carpeta `public/` a una carpeta temporal. Mantener `public/` chica y borrar esas carpetas temporales al terminar.
- **Probado en la nube el 18/11/2026** (sin placa de video, 4 núcleos). Funciona con estos dos ajustes:
  - `@react-three/postprocessing` fijado en **3.0.4**. Desde la 3.1, la etapa de efectos se arma un instante tarde y Remotion saca cuadros vacíos (solo el color de fondo).
  - WebGL por software: `chromiumOptions: { gl: "swangle" }` y el navegador `/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`.
  - Versiones que andan: remotion y @remotion/* 4.0.540, three 0.187.0, @react-three/fiber 9.8.2, postprocessing 6.39.6 y react 19.1.10.
  - Un cuadro de prueba a media escala tarda unos 25 a 30 s.
  - Un video de 10 s (300 cuadros a 1080x1920, 30 fps) tarda unos 15 min con 3 pestañas (`renderMedia` con `concurrency: 3` y `muted: true`; el audio se mezcla aparte).
