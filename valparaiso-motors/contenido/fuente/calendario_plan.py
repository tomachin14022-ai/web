"""Qué pasa cada día del calendario final (27/11/2026 al 28/02/2027).

Una sola fuente para la hoja única 'Calendario' y su versión para leer (PDF).
- PUBLICA: qué sale cada día (con el guion del banco y lo que cambia ese día).
- GRABA: qué se filma o se arma y cuándo.
- TAREAS: inauguración, anuncios, puesta a punto y revisiones.
- CONTEXTO: lo que pasa en Córdoba ese día.
La inauguración está puesta el sábado 19/12 (noche VIP el viernes 18/12), como en la investigación
(inauguracion-y-mudanza.md): antes de las fiestas y con el aguinaldo cobrado.
"""
import datetime as dt

from guiones_comun import CTA, FIN_ENT, LEGAL, KM, FAM, TODOS, ELEC, USADO, v

d = dt.date
INICIO = d(2026, 11, 27)
FIN = d(2027, 2, 28)
DIA_D = d(2026, 12, 19)
VIP = d(2026, 12, 18)

FERIADOS = {d(2026, 12, 7): "Día no laborable (lo decide cada empleador)", d(2026, 12, 8): "Feriado: Inmaculada Concepción",
            d(2026, 12, 25): "Feriado: Navidad", d(2027, 1, 1): "Feriado: Año Nuevo",
            d(2027, 2, 8): "Feriado: Carnaval", d(2027, 2, 9): "Feriado: Carnaval"}
MEDIO_DIA = {d(2026, 12, 24): "Nochebuena: se trabaja medio día", d(2026, 12, 31): "Fin de año: se trabaja medio día"}

REEL = "Reel (Instagram + Facebook + TikTok + YouTube Shorts, el mismo video sin marca de agua)"
CARRUSEL = "Carrusel (Instagram + Facebook)"

# ---------------------------------------------------------------- piezas que no están en el banco
CAR1 = v("CAR1", "¿Cuál se enchufa y cuál no? Los autos del salón", "Educar", TODOS, "Carrusel de clasificar",
         "Ocho autos del salón en tres grupos: los que se enchufan y también usan nafta, los que nunca se enchufan y los que solo usan enchufe. La placa 8 dice cuál te conviene.",
         "Carrusel 1080x1350 · 10 placas", "Sin personas (fotos propias del salón)",
         "¿CUÁL SE ENCHUFA Y CUÁL NO?", "",
         [("Placa 1", "", "Portada: los 8 autos recortados en dos filas de 4 sobre fondo papel (fotos propias, mismo ángulo de 3/4 de frente). El título arriba, en el centro.",
           "GRANDE: ¿CUÁL SE ENCHUFA Y CUÁL NO? | CHICO: 8 autos del salón, 3 grupos. En la placa 8, cuál te conviene a vos.", ""),
          ("Placa 2", "", "Ícono grande de enchufe + ícono de surtidor, en bordó, sobre fondo papel.",
           "GRANDE: SE ENCHUFAN Y TAMBIÉN USAN NAFTA | CHICO: Híbridos enchufables. El día a día lo hacés en eléctrico, con lo que cargaste en tu casa. Si se acaba la batería, siguen a nafta.", ""),
          ("Placa 3", "", "Eado Plus recortado de foto propia, grande; un enchufe chico al lado de la tapa de carga.",
           "GRANDE: CHANGAN EADO PLUS | CHICO: Hasta 132 km sin usar nafta* | LETRA CHICA: *Según la marca, ciclo NEDC (de laboratorio). En la calle hace menos.", ""),
          ("Placa 4", "", "CS55 Plus y Deepal S05 recortados, uno al lado del otro.",
           "GRANDE: CHANGAN CS55 PLUS · DEEPAL S05 | CHICO: Dos SUV que se cargan en tu casa. La S05: 100 km o más en eléctrico* | LETRA CHICA: *Según la marca, ciclo LEV2.", ""),
          ("Placa 5", "", "Ícono de enchufe tachado en bordó + los 3 autos recortados en fila.",
           "GRANDE: NUNCA SE ENCHUFAN | CHICO: Híbridos. La batería es chica y se carga sola: al frenar y con el motor. GWM ORA 05 · Haval H6 PRO HEV · Haval Jolion HEV.", ""),
          ("Placa 6", "", "H6 recortada; dos bidones dibujados, uno chico (ciudad) y uno más grande (ruta).",
           "GRANDE: GASTA MENOS EN LA CIUDAD QUE EN LA RUTA | CHICO: Haval H6 PRO HEV: 4,3 litros cada 100 km en ciudad y 5,8 en ruta* | LETRA CHICA: *Según la marca.", ""),
          ("Placa 7", "", "Ícono de rayo en bordó + ORA 03 y Easy 3 recortados.",
           "GRANDE: SOLO ENCHUFE, CERO NAFTA | CHICO: Eléctricos: GWM ORA 03 · JMEV Easy 3. Los dos hicieron unos 285 km por carga en pruebas de la prensa* | LETRA CHICA: *Parabrisas, 2026. Las marcas declaran 310 km (WLTP) y 330 km (CLTC).", ""),
          ("Placa 8", "", "Tres filas, cada una con su ícono (casa con cochera y edificios / casa con cochera y ruta / auto en la calle) y una flecha al grupo.",
           "GRANDE: ¿CUÁL TE CONVIENE? | CHICO: Cochera y casi todo ciudad → eléctrico · Cochera y también ruta → enchufable · Sin cochera → el que nunca se enchufa.", ""),
          ("Placa 9", "", "Fondo bordó #801628, letras blancas.",
           "GRANDE: LO HONESTO | CHICO: Los km de la ficha son de laboratorio: en la calle se hace menos. Por eso te mostramos también lo que midió la prensa.", ""),
          ("Placa 10", "", "Fondo papel. Botón bordó con letras blancas; ícono del avión de papel; logo negro chico abajo, sin caja.",
           "GRANDE: PEDINOS PRECIO Y FINANCIACIÓN | CHICO: Comentá TIPO y te escribimos por mensaje. ✈ Mandáselo a quien está por cambiar el auto.", "")],
         "Fotos propias de los 8 autos (mismo ángulo de 3/4 de frente, fondo limpio, sin patentes), recortadas · íconos simples de enchufe, surtidor y rayo.",
         "¿Cuál se enchufa y cuál no? 8 autos del salón en 3 grupos, y al final cuál te conviene. Se enchufan y también usan nafta (híbridos enchufables): Changan Eado Plus, CS55 Plus y Deepal S05. Nunca se enchufan (híbridos): GWM ORA 05, Haval H6 PRO HEV y Haval Jolion HEV. Solo enchufe, cero nafta (eléctricos): GWM ORA 03 y JMEV Easy 3. Autonomías según las marcas (NEDC, LEV2, WLTP, CLTC: de laboratorio) y pruebas de Parabrisas. Guardalo para cuando cambies el auto y mandáselo a quien está por cambiarlo. Si querés precio y cuota, comentá TIPO. Córdoba.",
         "#hibrido #autoelectrico #hibridoenchufable #autos #AutosCordoba", "TIPO",
         ojo="Si algún auto no está en el salón ese día, se saca de la placa y se corrige el número de la portada y de la descripción. Fotos propias, nunca generadas ni de otra concesionaria.",
         dificultad="Fácil", por_que="Contesta la confusión número uno del comprador ('¿cuál se enchufa?') y se guarda: los carruseles de referencia son los que más se guardan. La portada promete la respuesta de la placa 8, así se desliza hasta el final.",
         honesto="Los km de la ficha son de laboratorio: en la calle se hace menos.", fuentes="EADO-1, DEEPAL-3, H6-1, ORA03-2, JMEV-2, GEN-2")

CAR2 = v("CAR2", "Precios de enero: un modelo por placa", "Vender", f"{KM}; {FAM}", "Carrusel de precios con legal",
         "El precio y una cuota de ejemplo de cada modelo en stock, con el dato que lo hace distinto y el legal completo en cada placa.",
         "Carrusel 1080x1350 · 9 placas", "Sin personas (fotos propias)",
         "¿CUÁNTO SALE CADA UNO EN ENERO?", "",
         [("Placa 1", "", "Portada: los 6 modelos recortados en dos filas de 3, fondo papel. El título arriba, en el centro.",
           "GRANDE: ¿CUÁNTO SALE CADA UNO EN ENERO? | CHICO: 6 modelos con precio y una cuota de ejemplo. En la última placa, cómo pedir la tuya.", ""),
          ("Placa 2", "", "JMEV Easy 3, foto propia recortada. Precio grande en tinta, cuota en bordó.",
           "GRANDE: JMEV EASY 3 · $[..] DE CONTADO | CHICO: Eléctrico chico. Con lo que sale un tanque de 40 L de súper, lo cargás ~8 veces (estimado)* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *Cuenta nuestra con la súper a $[..] y el kWh de EPEC a $[..].", ""),
          ("Placa 3", "", "Changan Eado Plus, foto propia recortada.",
           "GRANDE: CHANGAN EADO PLUS · $[..] DE CONTADO | CHICO: Se enchufa: hasta 132 km sin nafta* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *Según la marca, ciclo NEDC (de laboratorio).", ""),
          ("Placa 4", "", "Haval Jolion HEV, foto propia recortada.",
           "GRANDE: HAVAL JOLION HEV · $[..] DE CONTADO | CHICO: Nunca se enchufa: unos 800 km por tanque* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *Cálculo de Autotest, tanque de 55 L.", ""),
          ("Placa 5", "", "Changan CS55 Plus, foto propia recortada.",
           "GRANDE: CHANGAN CS55 PLUS · $[..] DE CONTADO | CHICO: SUV que se enchufa: 21,7 km por litro en ciudad sin cargarla* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *Medido por Parabrisas.", ""),
          ("Placa 6", "", "GWM ORA 03, foto propia recortada.",
           "GRANDE: GWM ORA 03 · $[..] DE CONTADO | CHICO: Eléctrico: unos 285 km por carga en una prueba real* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *Medido por Parabrisas (la marca declara 310 km WLTP).", ""),
          ("Placa 7", "", "Haval H6 PRO HEV, foto propia recortada.",
           "GRANDE: HAVAL H6 PRO HEV · $[..] DE CONTADO | CHICO: SUV híbrida que nunca se enchufa, con 7 años de garantía* · O $[anticipo] + [N] cuotas de $[..] | LETRA CHICA: Precio sin impuestos nacionales $[..] · TNA [..] % · CFTEA [..] % · vigente del [..] al [..] en Córdoba · PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones · *7 años o 150.000 km, lo que ocurra primero.", ""),
          ("Placa 8", "", "Fondo bordó #801628, letras blancas.",
           "GRANDE: LO HONESTO | CHICO: La cuota de ejemplo depende del anticipo y del día. No mires solo la cuota: el costo total (CFTEA) está abajo en cada placa.", ""),
          ("Placa 9", "", "Fondo papel. Botón bordó con letras blancas; logo negro chico abajo, sin caja.",
           "GRANDE: PEDINOS PRECIO Y FINANCIACIÓN | CHICO: Comentá PRECIOS y te mandamos la cuenta de tu modelo con tu anticipo.", "")],
         "Fotos propias de cada modelo, recortadas, mismo ángulo · números de Administración del día.",
         "¿Cuánto sale cada uno en enero? Precio de contado y una cuota de ejemplo de 6 modelos: JMEV Easy 3 (con lo que sale un tanque de 40 L de súper lo cargás ~8 veces, estimado), Changan Eado Plus (hasta 132 km eléctricos, NEDC), Haval Jolion HEV (~800 km por tanque, Autotest), Changan CS55 Plus (21,7 km/l en ciudad sin cargarla, Parabrisas), GWM ORA 03 (~285 km reales, Parabrisas) y Haval H6 PRO HEV (7 años de garantía). Si querés la cuenta de tu modelo con tu anticipo, comentá PRECIOS. Córdoba. Precio de contado · precio sin impuestos nacionales · cuota de ejemplo · TNA · CFTEA. JMEV Easy 3: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. Changan Eado Plus: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. Haval Jolion HEV: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. Changan CS55 Plus: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. GWM ORA 03: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. Haval H6 PRO HEV: $[..] · $[..] · [N] cuotas de $[..] con $[..] de anticipo · [..] % · [..] %. Vigente del [..] al [..] en Córdoba. PARA MÁS INFORMACIÓN O LIMITACIONES APLICABLES CONSULTE EN www.valparaisomotors.com.ar/condiciones",
         "#precios #0km #financiacion #enero #AutosCordoba", "PRECIOS",
         ojo="Todos los números los da Administración con las listas de enero (tarea del 30/12) y se confirman el 7/1, el día que se arma. Si ajusta por UVA o CER: nunca 'cuota fija' ni 'sin interés'. Si un modelo no tiene stock, se saca su placa y se corrige el '6 modelos' de la portada y de la descripción.",
         dificultad="Fácil", por_que="En el pico de enero, el que ya decidió busca precio: el carrusel se guarda, se comparte y alimenta el anuncio de retargeting.",
         honesto="La cuota de ejemplo depende del anticipo y del día: el costo total de cada una está en la placa.", fuentes="C15V, EADO-1, JOLION-3, CS55-1, ORA03-2, H6-7")

RESPUESTA_1 = v("D19a", "Respuesta a @: '¿y cuánto dura la batería?'", "Educar", f"{ELEC}; {KM}", "Respuesta a un comentario real",
                "El vendedor contesta en video, con el comentario arriba, la duda que más aparece en los videos de autos que se enchufan: cuánto dura la batería. La respuesta está en la garantía.",
                "Reel o TikTok con la función 'responder con video'", "Vendedor 1",
                "El comentario real en pantalla (lo pone la función de responder)", "¿CUÁNTO DURA LA BATERÍA? ME LO PREGUNTARON ACÁ",
                [("0–2 s", "Me preguntaron cuánto dura la batería.", "La burbuja del comentario real arriba; el vendedor al lado de la tapa de carga.", "[COMENTARIO REAL]", "Pop"),
                 ("2–5 s", "Te lo muestro en un papel. Al final, lo que tenés que pedir.", "El vendedor levanta el papel de la garantía.", "AL FINAL: QUÉ PEDIR", "Pop"),
                 ("5–11 s", "No es como la del celular: está hecha para durar más, y tiene refrigeración propia.", "Un celular viejo al 40 % contra el dibujo de la batería del auto con líneas de frío.", "NO ES LA DEL CELULAR", "Pop"),
                 ("11–18 s", "Por eso la garantía de la batería es de 8 años o 150.000 kilómetros. Lo que pase primero.", "El papel de la garantía en primer plano; '8 AÑOS' se marca en bordó.", "BATERÍA: 8 AÑOS O 150.000 KM*", "Impacto"),
                 ("18–23 s", "Ocho años es más de lo que mucha gente se queda con un auto.", "Un almanaque que pasa 8 años de golpe.", "8 AÑOS", "Tic"),
                 ("23–28 s", "Lo honesto: la garantía tiene condiciones. Pedilas por escrito antes de comprar.", "El vendedor a cámara.", "PEDÍ LAS CONDICIONES POR ESCRITO", "Golpe"),
                 ("28–33 s", CTA + " Dejame tu pregunta y te contesto en el próximo.", "Logo chico.", "¿TU PREGUNTA? COMENTALA", "")],
                "Vendedor al lado del auto que se enchufa · papel de garantía real del modelo · celular viejo · el comentario real (lo muestra la función de responder).",
                "Nos preguntaron cuánto dura la batería. La respuesta está en la garantía: 8 años o 150.000 km en la batería del GWM ORA 03, del ORA 05 y del Deepal S05, y en el sistema híbrido del Changan Eado Plus (lo que ocurra primero, según cada marca). Pedí las condiciones por escrito. Mandáselo a quien tiene miedo de que la batería se gaste. Dejá tu pregunta y la contestamos en el próximo video. Córdoba.",
                "#bateria #autoelectrico #hibridoenchufable #garantia #AutosCordoba", "PREGUNTA",
                ojo="El 28/11 se exportan y clasifican los 142 comentarios del video EV/PHEV/HEV. Si la pregunta más repetida no es la de la batería, se responde esa con las mismas escenas y una de estas respuestas: '¿Y si no tengo cochera?' → 'Entonces no te compres uno que se enchufa: comprate el híbrido que nunca se enchufa' (D22); '¿Cuánto sale?' → precio del día con la placa legal 5 s; '¿Y en la ruta?' → la del video de la batería en la ruta (D29). Usar un comentario real, con las palabras de quien lo hizo.",
                dificultad="Fácil", por_que="Convierte la duda real de un video que ya funcionó en otro video, con contexto desde el cuadro 0 (en Perú, un 'Respuesta a @' sobre Changan pasó las 750.000 reproducciones).",
                honesto="La garantía de la batería tiene condiciones: pedilas por escrito.", fuentes="ORA03-4, ORA05-7, DEEPAL-4, EADO-12")

RESPUESTA_2 = v("D19b", "Respuesta a @: la duda del verano", "Educar", f"{KM}; {FAM}", "Respuesta a un comentario real",
                "La pregunta que más se repitió en los comentarios de enero y febrero, contestada en video por el vendedor.",
                "Reel o TikTok 25–40 s con la función 'responder con video'", "Vendedor 2",
                "El comentario real en pantalla", "ME PREGUNTARON ESTO",
                [("0–2 s", "[Lee el comentario tal cual.]", "La burbuja del comentario real arriba.", "[COMENTARIO]", "Pop"),
                 ("2–5 s", "Te lo muestro, no te lo cuento.", "Camina hacia la prueba (auto, taller, cargador o papel).", "TE LO MUESTRO", "Whoosh"),
                 ("5–22 s", "[Respuesta corta, con un dato con fuente y mostrando la prueba.]", "Un corte cada 2 s sobre lo que prueba la respuesta.", "[DATO + FUENTE CHICA]", "Pop en el dato"),
                 ("22–27 s", "[Lo que no sabemos o depende.]", "El vendedor a cámara.", "LO QUE DEPENDE", "Golpe"),
                 ("27–32 s", CTA + " Dejame tu pregunta y te contesto en el próximo.", "Logo chico.", "¿TU PREGUNTA? COMENTALA", "")],
                "Vendedor al lado de la prueba de la respuesta.",
                "Nos preguntaron: '[comentario]'. [Respuesta con su fuente.] Dejá tu pregunta y la contestamos en el próximo video. Córdoba.",
                "#preguntas #0km #autos #concesionaria #AutosCordoba", "PREGUNTA",
                ojo="Solo preguntas reales. Elegir la que más se repitió en la escucha de los lunes de enero y febrero. Si es de autonomía, usar el número medido el 6/1 (E25); si es de repuestos, los días que tardó el repuesto (D04); si es de precio, la placa legal 5 s.",
                dificultad="Fácil", por_que="Cada pregunta real repetida es un video que ya tiene público esperando la respuesta.",
                honesto="Si la respuesta es 'depende', se dice de qué depende.", fuentes="Comentarios reales de la cuenta")

# ---------------------------------------------------------------- serie "Plata a la vista" (desde el 1/12/2026)
# Por qué: 0 consultas con un carrusel educativo (1.000 vistas) y un reel sin cara (1.700). La investigación ya decía que lo que
# más pregunta el comprador es la plata de un auto concreto ('¿el precio publicado es el final?', '¿hay cuota en pesos?',
# '¿cuánto me dan por el mío?'), contada por una persona. Ver research_notes/.../por-que-cero-consultas.md.
PF1 = v("PF1", "Precio final, todo escrito: lo que cuesta llevarte esta SUV", "Vender", FAM, "Precio final desglosado",
        "El vendedor muestra en una hoja el total para llevarse una SUV del salón, línea por línea, y da vuelta la hoja: no hay nada más.",
        "Reel 50–55 s", "Vendedor 1 + Haval H6 PRO HEV + la hoja impresa con el desglose",
        "¿EL PRECIO PUBLICADO ES EL FINAL?", "LO QUE CUESTA DE VERDAD LLEVÁRTELA",
        [("0–3 s", "¿El precio publicado es el precio final?", "El vendedor apoya una hoja impresa sobre el capó de la SUV y la gira hacia la cámara.", "¿EL PRECIO PUBLICADO ES EL FINAL?", "Golpe"),
         ("3–8 s", "Un comprador escribió esto. Te muestro el total de esta, línea por línea.", "Arriba, el comentario real recortado, sin nombre ni sitio: 'cuesta 32.000 publicados y cuando vas te piden 2.500 más'.", "AL FINAL: EL TOTAL", "Pop"),
         ("8–14 s", "Precio de lista: [precio en pesos].", "La lapicera marca la primera línea de la hoja.", "LISTA: $[..]", "Tic"),
         ("14–21 s", "Flete y preentrega, que los cobramos nosotros: [monto]. Está escrito: no aparece después.", "Segunda línea marcada.", "FLETE + PREENTREGA: $[..]", "Tic"),
         ("21–28 s", "Inscripción en el registro y formularios: [monto], estimado para esta.", "Tercera línea marcada.", "REGISTRO: $[..] (ESTIMADO)", "Tic"),
         ("28–33 s", "Total para llevártela: [total]. No hay otra línea.", "El total se subraya en bordó; el vendedor da vuelta la hoja: está en blanco.", "TOTAL: $[..]", "Impacto"),
         ("33–40 s", "Lo honesto: lo del registro es un estimado. El número exacto sale con tus datos, y te lo damos por escrito.", "El vendedor a cámara.", "REGISTRO: EXACTO CON TUS DATOS", "Golpe"),
         ("40–43 s", "Es la Haval H6 PRO HEV.", "La SUV entera.", "HAVAL H6 PRO HEV", "Pop"),
         ("43–48 s", "", "Placa legal 5 segundos.", LEGAL, "Música baja"),
         ("48–54 s", CTA + " Comentá FINAL y te mando el total de cualquiera, por escrito.", "", "¿TU TOTAL POR ESCRITO? COMENTÁ FINAL", "")],
        "Hoja impresa con 4 líneas (lista, flete y preentrega, registro, total) y el dorso en blanco · lapicera · SUV entera · vendedor (3 tomas del gancho).",
        "¿El precio publicado es el final? Un comprador escribió en un sitio de autos: 'cuesta 32.000 publicados y cuando vas te piden 2.500 más'. Este es el total de una SUV del salón, línea por línea: lista $[..], flete y preentrega $[..], inscripción y formularios $[..] (estimado), total $[..]. Es la Haval H6 PRO HEV. Si querés el total de cualquiera de nuestros autos por escrito, comentá FINAL. Córdoba. [Legal completo.]",
        "#0km #precio #concesionaria #Haval #AutosCordoba", "FINAL",
        ojo="Solo si el dueño acepta publicar el flete y la preentrega. El total tiene que ser todo lo que paga el cliente (gestoría y sellados incluidos, si se cobran): si algo no se puede fijar, se dice en el video. Los números los da Administración el día que se graba. El comentario va sin nombre ni sitio en pantalla (la fuente queda en la descripción como 'un sitio de autos').",
        dificultad="Fácil",
        por_que="Es la duda de plata que más aparece en comentarios reales de compradores ('¿el precio publicado es el final?') y hay reclamos y fallos por gastos de entrega. Cox 2025: el que puede validar el precio confía más en la concesionaria. Y la cara del vendedor: en Instagram, las fotos con caras reciben más 'me gusta' y comentarios (Georgia Tech y Yahoo, 2014).",
        honesto="Lo del registro es un estimado: el número exacto sale con tus datos.",
        fuentes="16 Válvulas, comentario del 19/04/2026 (voz-del-cliente.md, duda 1); UCU y fallo de Bariloche (reddit.md); Cox Car Buyer Journey 2025")

def _stock(id_, codigo, autos, cuando, datos):
    escenas = [("0–3 s", "Lo que hay hoy, con precio final.", "El vendedor caminando entre los autos; el primero ya con su precio en pantalla.", "5 AUTOS · PRECIO FINAL DE HOY", "Whoosh"),
               ("3–7 s", "Todo incluido. Van del más caro al más barato.", "", "AL FINAL: EL MÁS BARATO", "Pop")]
    t = 7
    for i, (ve, dice, texto) in enumerate(autos, start=1):
        escenas.append((f"{t}–{t + 5} s", f"Este: [precio final]. {dice}", ve, f"{i}/5 · $[..] · {texto}", "Tic"))
        t += 5
    escenas += [(f"{t}–{t + 4} s", "Lo honesto: son los de hoy. Si la lista cambia, cambian.", "El vendedor a cámara.", "PRECIOS DE HOY", "Golpe"),
                (f"{t + 4}–{t + 9} s", "Son, en orden: [los cinco modelos].", "Placa con los cinco nombres y su precio, el más barato resaltado en bordó.", "[LOS 5 MODELOS CON SU PRECIO]", "Impacto"),
                (f"{t + 9}–{t + 14} s", "", "Placa legal 5 segundos.", LEGAL, "Música baja"),
                (f"{t + 14}–{t + 20} s", CTA + f" Comentá {codigo} y te mando el desglose.", "", f"¿EL DESGLOSE? COMENTÁ {codigo}", "")]
    modelos = ", ".join(ve.split(",")[0] for ve, _, _ in autos)
    return v(id_, f"Lo que hay hoy en el salón, con precio final ({cuando})", "Vender", f"{KM}; {FAM}", "Stock con precio",
             "El vendedor recorre cinco autos del salón con el precio final de hoy en pantalla, del más caro al más barato, y nombra los modelos recién al final.",
             "Reel 50–55 s", "Vendedor 2 caminando por el salón",
             "5 AUTOS · PRECIO FINAL DE HOY", "",
             escenas,
             f"Un plano por auto, mismo encuadre y misma altura · el vendedor caminando · placa final con la lista. Autos: {modelos}. Ordenarlos el día de grabar del más caro al más barato.",
             f"Lo que hay hoy en el salón, con precio final de contado (con flete, preentrega e inscripción), del más caro al más barato: [modelo] $[..]; [modelo] $[..]; [modelo] $[..]; [modelo] $[..]; [modelo] $[..]. Precios de hoy. {datos} Si querés el desglose del que te interese, comentá {codigo}. Córdoba. [Legal completo.]",
             "#0km #precios #concesionaria #stock #AutosCordoba", codigo,
             ojo="Solo autos que estén en el salón ese día y con el precio final que da Administración (el mismo criterio que el video del total escrito). Si un auto no está, se cambia por otro con su dato de la hoja 'Datos de los autos'.",
             dificultad="Fácil",
             por_que="El que está por comprar busca modelo y precio: en los comentarios de compradores se repite 'me interesa, ¿precio?' en notas de prensa (voz-del-cliente.md, duda 8). En foros de concesionarias, lo que se recomienda de forma constante es un video corto de unidades concretas con un pedido al final (DealerRefresh).",
             honesto="Son los precios de hoy: si la lista cambia, cambian.",
             fuentes="")

ST1 = _stock("ST1", "STOCK",
             [("GWM ORA 03, de frente", "Eléctrico: hizo 285 km en una prueba real.", "ELÉCTRICO · ~285 KM REALES*"),
              ("Haval Jolion HEV, de 3/4", "Nunca se enchufa: unos 800 km por tanque.", "HÍBRIDO · ~800 KM POR TANQUE*"),
              ("Mitsubishi L200, con la caja abierta", "En la caja le cargás 1.025 kilos.", "1.025 KG DE CARGA*"),
              ("GWM ORA 05 HEV, de 3/4", "Nunca se enchufa: frenó de 100 a 0 en 42 metros.", "HÍBRIDO · FRENÓ EN 42,2 M*"),
              ("JMEV Easy 3, al lado de una cochera marcada", "Mide 3,72 metros: entra en cualquier cochera.", "ELÉCTRICO · 3,72 M*")],
             "semana 1",
             "Datos: ORA 03 (~285 km) y ORA 05 (frenada de 42,2 m), pruebas de Parabrisas; Jolion HEV (~800 km por tanque), cálculo de Autotest; L200 (1.025 kg), brochure oficial; Easy 3 (3,72 m), Parabrisas.")
ST2 = _stock("ST2", "SALON",
             [("Haval H6 PRO HEV, de 3/4", "Gasta menos en la ciudad que en la ruta, según la marca.", "HÍBRIDO · 4,3 L CIUDAD*"),
              ("Mitsubishi Outlander, con la tercera fila levantada", "Siete asientos y tracción integral.", "7 ASIENTOS · 4X4*"),
              ("Changan CS55 Plus, de 3/4", "Se enchufa: casi 22 km por litro sin cargarla.", "~22 KM/L SIN CARGAR*"),
              ("Deepal S05, con la puerta abierta", "Se enchufa: 100 km o más en eléctrico, según la marca.", "100+ KM ELÉCTRICOS*"),
              ("Changan Eado Plus, con el cable puesto", "Se enchufa: hasta 132 km sin nafta, según la marca.", "HASTA 132 KM SIN NAFTA*")],
             "semana 2",
             "Datos: H6 PRO HEV (4,3 L/100 km en ciudad), Deepal S05 (100 km o más, ciclo LEV2) y Eado Plus (132 km, ciclo NEDC), según las marcas; Outlander, ficha oficial; CS55 Plus (21,7 km/l en ciudad sin cargar), prueba de Parabrisas.")
ST1["fuentes"] = "ORA03-2, JOLION-3, L200-1, ORA05-4, JMEV-4"
ST2["fuentes"] = "H6-1, OUT-1, CS55-1, DEEPAL-3, EADO-1"

CU1 = v("CU1", "Tu cuota en pesos: esta SUV, este anticipo, dos caminos", "Vender", f"{KM}; {FAM}", "Cuota real de un auto concreto",
        "Con un anticipo concreto, el vendedor muestra las dos cuotas posibles de una SUV del salón y el costo total de cada una.",
        "Reel 48–53 s", "Vendedor 2 + Deepal S05 + una calculadora",
        "¿CUÁNTO POR MES?", "CON $[..] DE ANTICIPO: ¿CUÁNTO POR MES?",
        [("0–3 s", "¿Cuánto pagás por mes por esta SUV?", "La SUV en el salón; el vendedor con una calculadora en la mano.", "¿CUÁNTO POR MES?", "Whoosh"),
         ("3–8 s", "Con [anticipo] de anticipo. Dos caminos, y al final el número que de verdad importa.", "", "ANTICIPO $[..] · AL FINAL: EL NÚMERO QUE IMPORTA", "Pop"),
         ("8–16 s", "Camino uno: [N] cuotas de [cuota], fijas. El seguro va aparte.", "Bloques de cuotas iguales que se apilan.", "FIJA: [N] × $[..] + SEGURO", "Tic"),
         ("16–24 s", "Camino dos: UVA. Arranca en [cuota], pero sube con la inflación.", "Bloques que crecen mes a mes.", "UVA: DESDE $[..] · SUBE", "Tic"),
         ("24–32 s", "Pero no mires la cuota: mirá el costo total. El primero, [..] por ciento. El segundo, [..] por ciento más la inflación.", "Una barra de costo total por camino.", "COSTO TOTAL: [..] % · [..] % + INFLACIÓN", "Impacto"),
         ("32–38 s", "Lo honesto: tasa cero no es gratis. El seguro y los gastos también son costo.", "El vendedor a cámara.", "TASA 0 NO ES GRATIS", "Golpe"),
         ("38–41 s", "Es la Deepal S05.", "La SUV entera.", "DEEPAL S05", "Pop"),
         ("41–46 s", "", "Placa legal 5 segundos.", LEGAL, "Música baja"),
         ("46–52 s", CTA + " Comentá CUOTA y decime cuánto ponés: te mando tus dos cuentas.", "", "¿TU CUOTA? COMENTÁ CUOTA", "")],
        "SUV en el salón · calculadora · bloques animados (Canva o CapCut) · vendedor (3 tomas del gancho).",
        "¿Cuánto pagás por mes por esta SUV? Con $[..] de anticipo, dos caminos en pesos: [N] cuotas fijas de $[..] más el seguro (costo total [..] %), o UVA desde $[..], que sube con la inflación (costo total [..] % más la inflación). No mires solo la cuota: mirá el costo total. Es la Deepal S05. Si querés tus dos cuentas con tu anticipo, comentá CUOTA. Córdoba. [Legal completo.]",
        "#financiacion #cuotas #0km #Deepal #AutosCordoba", "CUOTA",
        ojo="Las dos líneas y sus CFTEA las da Administración el día que se graba (la del 26/11 en deepal.com.ar decía tasa fija 0 % en 18 cuotas hasta $20.000.000, con CFTEA desde 43,72 %: ya venció). Nunca 'cuota fija' para la UVA ni 'sin interés'. Sin nombrar el banco.",
        dificultad="Fácil",
        por_que="Las dudas de plata más repetidas por compradores reales son '¿hay financiación en pesos?' y 'la tasa 0 es un verso' (voz-del-cliente.md, dudas 2 y 4). La cuota de un auto concreto, con un anticipo concreto, contesta las dos.",
        honesto="Tasa cero no es gratis: el seguro y los gastos también son costo.", fuentes="DEEPAL-8")

TA1 = v("TA1", "Tasación en vivo: ¿cuánto te dan por tu auto?", "Vender", USADO, "Tasación en vivo de un usado real",
        "Se tasa delante de la cámara el usado real de un cliente (o de alguien del equipo, dicho en el video), con el número por escrito, y cuánto le falta para un 0 km.",
        "Reel 50–56 s", "Vendedor 1 + el tasador + el dueño del usado (con autorización firmada)",
        "¿CUÁNTO TE DAN POR TU AUTO?", "LO TASAMOS DELANTE TUYO",
        [("0–3 s", "¿Cuánto te dan por tu auto acá?", "Un usado real entra al salón; el tasador ya lo está mirando.", "¿CUÁNTO TE DAN POR TU AUTO?", "Motor"),
         ("3–8 s", "Lo trajo [nombre]. Lo tasamos delante tuyo, y al final el número.", "El dueño da la llave (con autorización firmada).", "[MODELO Y AÑO] · AL FINAL: EL NÚMERO", "Pop"),
         ("8–16 s", "Lo que miramos: kilómetros, service, cubiertas, chapa y papeles.", "Cortes rápidos: tablero, libreta de service, dibujo de la cubierta, un rayón, la cédula.", "KM · SERVICE · CUBIERTAS · CHAPA · PAPELES", "Tic por corte"),
         ("16–23 s", "Y la referencia de la guía de precios, para ese año y versión.", "El celular con la guía de precios (sin logo).", "REFERENCIA: $[..]", "Pop"),
         ("23–29 s", "Tasación: [monto]. Por escrito, y vale [N] días.", "El tasador escribe el número en una hoja y la firma.", "TASACIÓN: $[..] · VALE [N] DÍAS", "Impacto"),
         ("29–36 s", "Lo honesto: te pagamos menos que si lo vendés vos. Ganás no mostrarlo a desconocidos y cerrar en el día.", "El vendedor a cámara.", "MENOS QUE VENDERLO VOS · PERO EN EL DÍA", "Golpe"),
         ("36–42 s", "Entonces, con eso y [monto] más, se lleva este.", "El dueño al lado del 0 km que eligió.", "TU AUTO + $[..] = 0 KM", "Impacto"),
         ("42–45 s", "Es el [modelo del 0 km].", "", "[MODELO DEL 0 KM]", "Pop"),
         ("45–50 s", "", "Placa legal 5 segundos.", LEGAL, "Música baja"),
         ("50–56 s", CTA + " Comentá TASACION con modelo y año y te paso un valor de referencia.", "", "¿EL TUYO? COMENTÁ TASACION", "")],
        "Usado real con la patente tapada · tablero · libreta de service · cubierta · cédula (tapada) · hoja firmada · el dueño con el 0 km · vendedor.",
        "¿Cuánto te dan por tu auto? Tasamos uno real delante de la cámara: [modelo y año], [km]. Miramos kilómetros, service, cubiertas, chapa y papeles, y la referencia de la guía de precios. Tasación: $[..], por escrito y válida [N] días. Con eso y $[..] más, se llevó un [modelo del 0 km]. Ojo: te pagamos menos que si lo vendés vos; lo que ganás es cerrar en el día y no mostrarlo a desconocidos. Si querés un valor de referencia del tuyo, comentá TASACION con modelo y año. Córdoba. [Legal completo.]",
        "#usados #tasacion #0km #permuta #AutosCordoba", "TASACION",
        ojo="Auto real de un cliente o de alguien del equipo (si es del equipo, se dice). Autorización de imagen firmada y patente y cédula tapadas. El número de la tasación es real y se respeta por escrito. Por mensaje se da un rango de referencia, nunca un número cerrado sin ver el auto. El dueño acepta mostrar la diferencia.",
        dificultad="Media",
        por_que="La tasación del usado es uno de los momentos en que más se abandona la compra (Cox, '4 Key Drivers', 2025) y Córdoba es una plaza de usados fuerte: el que va a cambiar el auto quiere saber cuánto le dan antes de ir.",
        honesto="Te pagamos menos que si lo vendés vos: lo que ganás es cerrar en el día.", fuentes="Cox, The 4 Key Drivers of Car Shopper Satisfaction (2025); comprador-y-benchmarks.md")

EXTRA = {g["id"]: g for g in (CAR1, CAR2, RESPUESTA_1, RESPUESTA_2, PF1, ST1, ST2, CU1, TA1)}

# ---------------------------------------------------------------- lo que sale cada día
# (fecha, hora, formato, id del guion, {ajuste, gancho_b, historia, plan_b})
PRECIO_PRIMERO = "Probarlo como reel de prueba (Instagram lo muestra solo a no seguidores) contra el gancho A, y quedarse con el de menos salto a los 3 s para la próxima pieza parecida."
PUBLICA = [
    (d(2026, 11, 30), "12:30", CARRUSEL, "CAR1", dict(historia="Encuesta: '¿Tu próximo auto: se enchufa o no?' (Sí / No / No sé). A los que digan 'No sé', mandarles el carrusel por mensaje.")),
    (d(2026, 12, 1), "19:30", REEL, "D26", dict(historia="Quiz: '¿Qué tenés que pedir por escrito antes de la seña? Fecha de entrega / Precio final / Las dos' (la correcta: las dos).")),
    (d(2026, 12, 9), "19:30", REEL, "D28", dict(historia="Encuesta: '¿Que no tenga rueda de auxilio te cambia la decisión?' (Sí / No). Responder a cada 'Sí' por mensaje con lo que trae en su lugar.")),
    (d(2026, 12, 3), "19:30", REEL, "V01", dict(gancho_b="[PRECIO EN PESOS]: UN AUTO QUE SE ENCHUFA. ¿CUÁL ES?",
                                                 historia="Pregunta: '¿Cuántos km hacés por día? Te hago la cuenta de la nafta' → contestar a cada uno por mensaje con su cuenta (km × 22 × 8 ÷ 100 × precio de la nafta).")),
    (d(2026, 12, 5), "19:30", REEL, "E16", dict(historia="Caja de preguntas: '¿Dónde creés que queda el nuevo Valparaiso?' + cuenta regresiva al sábado 19/12.")),
    (d(2026, 12, 7), "19:30", REEL, "CU1", dict(historia="Pregunta: '¿Cuánto podés poner de anticipo?' → a cada uno, por mensaje, sus dos cuotas con el costo total.")),
    (d(2026, 12, 2), "19:30", REEL, "PF1", dict(ajuste="Ayer salió 'antes de dejar una seña, pedí esto por escrito': hoy lo cumplimos con un auto del salón. PLAN B si Administración no da hoy el total completo: sale D06 (grabado el 30/11) y este pasa al primer día en que esté el número.",
                                                 plan_b="D06",
                                                 historia="'Ayer te dijimos que pidas el total por escrito: acá está el nuestro' + sticker de enlace 'Pedí el total de tu auto' (código FINAL).")),
    (d(2026, 12, 4), "19:30", REEL, "ST1", dict(historia="Una historia por auto con su precio final, en el mismo orden del video, y encuesta: '¿Cuál te llevás?'")),
    (d(2026, 12, 11), "19:30", REEL, "ST2", dict(historia="Una historia por auto con su precio final y encuesta: '¿Cuál te llevás?' A los que votan, mensaje con el desglose.")),
    (d(2026, 12, 10), "19:30", REEL, "V12", dict(ajuste="Faltan 9 días. Si la fachada todavía no está lista, se graba el equipo con el cartel y la calle, nunca imágenes generadas.",
                                                  historia="Sticker de cuenta regresiva al sábado 19/12 + sticker de enlace 'Pedí tu turno de prueba' (código TURNO).")),
    (d(2026, 12, 12), "19:30", REEL, "TA1", dict(historia="Caja de preguntas: 'Decime modelo, año y km de tu auto' → a cada uno, por mensaje, un rango de referencia y la invitación a tasarlo en el local.")),
    (d(2026, 12, 14), "19:30", REEL, "E17", dict(ajuste="Faltan 5 días: cerrar con 'el sábado te lo mostramos'. Plan B si el salón no está listo el fin de semana: se publica una cuenta regresiva con el equipo y el cartel, y el acelerado de vacío a lleno se filma el 19 a la mañana y va dentro de 'Así fue' (21/12).", historia="Cuenta regresiva + historias del armado (con el equipo, sin clientes).")),
    (d(2026, 12, 16), "19:30", REEL, "V13", dict(ajuste="Faltan 3 días: decir el día y el horario reales.", historia="Sticker de enlace 'Turno de prueba para el sábado' (código TURNO). Mostrar cuántos turnos quedan, si es real.")),
    (d(2026, 12, 17), "19:30", REEL, "D18", dict(cambios=[("Te adelanto: solo, no. Pero al final te muestro con qué sí.", "Te adelanto: solo, no. Pero si lo cobrás esta semana, al final te muestro con qué sí.")],
                                                  historia="Encuesta: '¿El aguinaldo va a: vacaciones / auto / ahorro?' A los que digan 'auto', mensaje con un ejemplo de anticipo y cuota con CFT.")),
    (d(2026, 12, 21), "19:30", REEL, "E18", dict(historia="Las mejores fotos del día abierto (solo con autorización) + 'Gracias, Córdoba'.")),
    (d(2026, 12, 23), "19:30", REEL, "D23", dict(cambios=[("Antes de viajar: aprendé a usar el kit", "Antes de salir a la ruta: aprendé a usar el kit")],
                                                  historia="Encuesta: '¿Sabés si tu auto tiene rueda de auxilio o kit? Sí / No sé'. A los 'No sé': 'pasá y te lo mostramos'.")),
    (d(2026, 12, 24), "10:00", REEL, "E19", dict(historia="Horario de fiestas fijo en una historia destacada.")),
    (d(2026, 12, 26), "19:30", REEL, "E06", dict(historia="Pregunta: '¿A dónde te vas de vacaciones?' (sirve para el próximo 'Respuesta a @').")),
    (d(2026, 12, 28), "19:30", REEL, "D11", dict(historia="Quiz: '¿Cuánto más pagás por pasada en la cabina que con TelePEAJE? $500 / $1.068 / $2.000' (la correcta: $1.068).")),
    (d(2026, 12, 30), "19:30", REEL, "E27", dict(historia="Encuesta: '¿Cuánto creés que gastás cada 100 km?' (menos de $10.000 / entre 10 y 17 mil / más).")),
    (d(2027, 1, 2), "19:30", REEL, "D29", dict(cambios=[("¿Conocés a alguien con miedo a quedarse tirado? Mandáselo.", "¿Conocés a alguien que se va de vacaciones con miedo a quedarse tirado? Mandáselo.")],
                                                historia="Encuesta: '¿Te da miedo quedarte sin batería en la ruta?' (Sí / No).")),
    (d(2027, 1, 4), "19:30", REEL, "V11", dict(ajuste="Primera semana del pico de enero. PLAN B si el 28/12 no hay condición confirmada por escrito (sin placa legal de promo): gancho 'SI ESPERASTE A ENERO PARA CAMBIAR EL AUTO' · 'Esta semana, en el local nuevo: te tasamos tu auto en el día, por escrito y con fecha' · 'y lo manejás antes de decidir, con turno de 30 minutos' · 'Pedinos precio y financiación de cualquiera de nuestros autos. Comentá APERTURA.'", historia="Sticker de enlace con APERTURA + cuenta regresiva al último día de la promo.")),
    (d(2027, 1, 6), "19:30", REEL, "E09", dict(ajuste="El festival de Jesús María arranca mañana (del 7 al 17/1): por eso el cuadro 0 y la descripción dicen 'si vas al festival' (la voz del gancho no cambia). No usar el nombre ni el logo del festival como si fueran socios.",
             cambios=[("¿CUÁNTO GASTÁS?", "SI VAS AL FESTIVAL: ¿CUÁNTO GASTÁS?"), ("¿Cuánto gastás para ir a Jesús María y volver?", "Si vas al festival: ¿cuánto gastás para ir a Jesús María y volver?")],
                                                historia="Quiz: '¿Cuánto sale ir a Jesús María y volver a nafta? $8.000 / $19.400 / $30.000'.")),
    (d(2027, 1, 7), "19:30", REEL, "V14", dict(gancho_b="[PRECIO EN PESOS]: UNA SUV FAMILIAR QUE SE ENCHUFA. ¿CUÁL ES? TE LO CUENTO",
                                                historia="Caja de preguntas: '¿Qué querés saber de esta SUV?' → las respuestas van a 'Respuesta a @'.")),
    (d(2027, 1, 8), "12:30", CARRUSEL, "CAR2", dict(historia="Sticker de enlace 'Tu cuota por WhatsApp' (el link de WhatsApp con el código PRECIOS).")),
    (d(2027, 1, 16), "19:30", REEL, "E02", dict(ajuste="Usar el precio del ticket real del café del video y rehacer las tres cuentas con ese número.", historia="Quiz: '¿Cuántos km hace un eléctrico con lo que sale un café? 23 / 36 / 65' (la correcta: 65).")),
    (d(2027, 1, 11), "19:30", REEL, "D19a", dict(historia="Caja de preguntas: 'Preguntame lo que quieras del auto que se enchufa'.")),
    (d(2027, 1, 13), "19:30", REEL, "D02", dict(historia="Encuesta: '¿Enchufe o nafta?' y después, en otra historia, el veredicto del video.")),
    (d(2027, 1, 14), "19:30", REEL, "V15", dict(gancho_b="[PRECIO EN PESOS]: UN 0 KM ELÉCTRICO PARA LA CIUDAD. TE LO MUESTRO",
                                                 historia="Encuesta: '¿Lo usarías solo para la ciudad?' (Sí / No).")),
    (d(2027, 1, 9), "19:30", REEL, "E25", dict(historia="Quiz antes de verlo: '¿Cuántos km eléctricos creés que hizo?' (3 opciones alrededor del número real). Al otro día, la respuesta.")),
    (d(2027, 1, 18), "19:30", REEL, "D21", dict(ajuste="Actualizar el ejemplo de CFT con una financiación vigente ese día (la del 26/11 ya venció).",
                                                 historia="Quiz: 'Tasa 0 %: ¿el costo total puede pasar el 40 %? Sí / No' (la correcta: sí).")),
    (d(2027, 1, 27), "19:30", REEL, "D24", dict(historia="Encuesta: '¿Creías que el número del folleto era el real?'")),
    (d(2027, 1, 21), "19:30", REEL, "E10", dict(ajuste="El festival de Cosquín arranca el sábado 23 (hasta el 31/1): por eso el cuadro 0 y la descripción dicen 'si vas este finde' (la voz del gancho no cambia). Sin usar el nombre ni el logo del festival como si fueran socios.",
             cambios=[("¿SIN NAFTA A COSQUÍN?", "SI VAS ESTE FINDE: ¿SIN NAFTA A COSQUÍN?"), ("¿Se puede ir a Cosquín y volver sin gastar nafta?", "Si vas este finde: ¿se puede ir a Cosquín y volver sin gastar nafta?")],
                                                 historia="Cuenta regresiva al sábado 23/1 + 'en Cosquín hay un cargador público de la provincia'.")),
    (d(2027, 1, 23), "19:30", REEL, "V19", dict(gancho_b="[PRECIO EN PESOS]: 7 ASIENTOS, HECHA EN JAPÓN. TE LA MUESTRO",
                                                 historia="Pregunta: '¿Cuántos son en tu familia?' → a los de 5 o más, mensaje con la Outlander.")),
    (d(2027, 1, 25), "19:30", REEL, "D13", dict(historia="Caja de preguntas: '¿Qué te cobraron aparte la última vez que compraste un auto?'")),
    (d(2027, 1, 20), "19:30", REEL, "D22", dict(historia="Encuesta: '¿Tenés cochera con enchufe?' (Sí / No). Sirve para saber a quién ofrecerle enchufable y a quién híbrido.")),
    (d(2027, 1, 28), "19:30", REEL, "V16", dict(gancho_b="[PRECIO EN PESOS]: UNA SUV QUE SE ENCHUFA Y TIENE PUERTAS SIN MARCO",
                                                 historia="Encuesta: '¿Puertas sin marco: te gustan?' (Sí / No).")),
    (d(2027, 1, 30), "19:30", REEL, "E01", dict(historia="Quiz: '¿En cuántos segundos llega a 100 este híbrido? 12 / 10 / menos de 8'.")),
    (d(2027, 2, 1), "19:30", REEL, "E12", dict(
                                                historia="Encuesta: '¿Le entendió al cordobés?' (Sí / No) y la toma del pedido que falló.")),
    (d(2027, 2, 3), "19:30", REEL, "D03", dict(historia="Caja de preguntas: '¿Qué te preocupa de comprar un auto chino?' → las respuestas van a 'Respuesta a @'.")),
    (d(2027, 2, 4), "19:30", REEL, "V21", dict(ajuste="Usar la financiación en pesos vigente ese día.", historia="Pregunta: '¿Cuánto podés poner de anticipo?' → responder por mensaje con un ejemplo con CFT.")),
    (d(2027, 2, 6), "19:30", REEL, "E07", dict(cambios=[("¿ENTRA EL ASADO PARA 15?", "FINDE LARGO: ¿ENTRA EL ASADO PARA 15?"), ("¿Entra el asado del domingo para 15?", "Finde largo: ¿entra el asado del domingo para 15?")], historia="Pregunta: '¿Qué no puede faltar en tu asado?'")),
    (d(2027, 2, 10), "19:30", REEL, "D04", dict(historia="Quiz: '¿Cuántos días creés que tardó el repuesto? 3 / 10 / 30' (al otro día, la respuesta real).")),
    (d(2027, 2, 11), "19:30", REEL, "V02", dict(gancho_b="[PRECIO EN PESOS]: UNA SUV HÍBRIDA QUE NUNCA SE ENCHUFA. TE LO MUESTRO",
                                                 historia="Encuesta: '¿Manejás más en ciudad o en ruta?'")),
    (d(2027, 2, 13), "19:30", REEL, "E03", dict(historia="Quiz: '¿Qué había debajo del auto?' (piedra / juguete / nada).")),
    (d(2027, 2, 15), "19:30", REEL, "D19b", dict(historia="Caja de preguntas nueva para el próximo 'Respuesta a @'.")),
    (d(2027, 2, 17), "19:30", REEL, "D05", dict(historia="Encuesta: '¿Tu casa es monofásica o trifásica?' (Mono / Tri / No sé). A los 'No sé': 'mirá tu factura o preguntale a un electricista'.")),
    (d(2027, 2, 18), "19:30", REEL, "V06", dict(gancho_b="[PRECIO EN PESOS]: 5 ESTRELLAS Y MÁS DE UNA TONELADA EN LA CAJA",
                                                 ajuste="Falta menos de un mes para Expoagro (9 al 12/3): si van, decirlo al final.",
                                                 historia="Pregunta: '¿Qué cargás en la chata?'")),
    (d(2027, 2, 20), "19:30", REEL, "E28", dict(plan_b="E15", ajuste="Si no se cerró la colaboración con el creador, sale el plan B (E15, 'Primera vez en un eléctrico').",
                                                 historia="Compartir la publicación en colaboración (o el plan B) con una encuesta: '¿Lo probarías?'")),
    (d(2027, 2, 22), "19:30", REEL, "V17", dict(gancho_b="[PRECIO EN PESOS]: ¿A BUENOS AIRES CON UN SOLO TANQUE? TE LO MUESTRO",
                                                 historia="Encuesta: '¿Ciudad o ruta?'")),
    (d(2027, 2, 24), "19:30", REEL, "D27", dict(historia="Encuesta: '¿Te frena pensar que la marca se puede ir?' (Sí / No).")),
    (d(2027, 2, 25), "19:30", REEL, "V08", dict(historia="Pregunta: '¿Cuántos autos tiene tu empresa?' → mensaje con la cuenta de su flota.")),
    (d(2027, 2, 27), "19:30", REEL, "E23", dict(ajuste="Cierra los tres meses: antes de publicar, armar en el perfil la historia destacada 'Mitos' con los videos de la batería (2/1), el folleto (27/1) y la trifásica (17/2).",
             cambios=[("¿Cuántas acertaste? Mandáselo", "¿Cuántas acertaste? Cada mito tiene su video en el perfil. Mandáselo"), ("¿Cuántas acertaste? Córdoba.", "¿Cuántas acertaste? Cada mito tiene su video en el perfil. Córdoba.")], historia="Quiz con uno de los mitos del video y link a los videos destacados.")),
]

PUBLICA.sort(key=lambda x: x[0])

# ---------------------------------------------------------------- qué se graba o se arma (fecha → [(id, nota)])
GRABA = {
    d(2026, 11, 28): [("CAR1", "Armado de las 10 placas en Canva, con las fotos de la mañana.")],
    d(2026, 11, 30): [("D26", ""), ("D06", "Pedir una factura de EPEC de muestra (sin datos personales)."), ("V01", "Además, 10 min de mapa: el recorrido Mendiolaza → centro para la animación.")],
    d(2026, 12, 1): [("PF1", "Con la hoja que arma Administración hoy (lista, flete y preentrega, registro estimado, total). Sin el total completo, no se graba."), ("D28", ""),
                     ("ST1", "Con los 5 precios finales que da Administración hoy. Ordenar los autos del más caro al más barato.")],
    d(2026, 12, 2): [("E16", "20 minutos en la obra: tomas con pistas reales, sin mostrar la dirección."), ("CU1", "Con las dos líneas vigentes que da Administración (cuota, TNA y CFTEA de cada una) y un anticipo redondo.")],
    d(2026, 12, 9): [("V12", "Fachada, salón y taller del local nuevo, de día."), ("V13", ""), ("D18", "")],
    d(2026, 12, 10): [("D23", "Abrir el baúl de cada auto del salón y anotar qué trae para un pinchazo."), ("E06", ""),
                      ("ST2", "Con los 5 precios finales del día. Ordenar los autos del más caro al más barato."),
                      ("TA1", "Un cliente que viene a tasar su auto esta semana (o alguien del equipo), con autorización firmada. Coordinarlo el 7/12.")],
    d(2026, 12, 12): [("E17", "Cámara fija en trípode durante el armado del salón (sábado y domingo): de vacío a lleno.")],
    d(2026, 12, 18): [("E18", "Noche VIP: la llegada, las palabras, el corte de cinta y el recorrido (solo personas con autorización firmada).")],
    d(2026, 12, 19): [("E19", "A las 8:15, antes del brief: un plano de 1 s por persona del equipo, mismo encuadre, y un plano grupal."),
                      ("E18", "Día abierto: la apertura, las pruebas de manejo y la actividad de los chicos, un clip por hora (solo personas con autorización; chicos con firma de los padres).")],
    d(2026, 12, 22): [("D11", ""), ("E27", ""), ("D29", "El dueño graba la voz en ElevenLabs con el guion de 'Qué se dice' (sin números de línea). Se anima entre el 23 y el 30/12 con Claude Code y HyperFrames, en el estilo del explicador EV/PHEV/HEV.")],
    d(2026, 12, 29): [("V11", "Solo con la promo confirmada por escrito (28/12)."), ("V14", ""), ("E02", "Comprar el café antes y guardar el ticket: el precio del ticket manda."), ("D02", "")],
    d(2027, 1, 4): [("E09", "Viaje medido a Jesús María por la mañana: tablero en 0 al salir y foto del tablero al llegar, mismo encuadre.")],
    d(2027, 1, 5): [("V15", ""), ("D21", "Pedir a Administración una financiación con 'tasa 0' vigente y su CFT."), ("V19", "")],
    d(2027, 1, 7): [("CAR2", "Con las listas de precios de enero que confirma Administración.")],
    d(2027, 1, 6): [("E25", "Todo el día: Eado cargado al 100 % la noche anterior, recorrido mixto definido antes, foto del tablero cada 20 km y el momento exacto en que prende la nafta. Anotar temperatura y uso del aire.")],
    d(2027, 1, 11): [("D19a", "Se graba el mismo día, en una toma.")],
    d(2027, 1, 12): [("D24", ""), ("D13", "Administración arma el ticket real de un auto con todos los costos del día."), ("D22", "")],
    d(2027, 1, 19): [("E10", "Viaje a Cosquín con el Eado cargado al 100 % la noche anterior."), ("V16", ""), ("E01", "")],
    d(2027, 1, 26): [("D03", ""), ("V21", ""), ("E12", "Vendedor con tonada al volante del Eado; grabar 8 pedidos y usar los 4 mejores, incluido uno que falle.")],
    d(2027, 1, 27): [("D04", "Pedir el repuesto hoy y filmar 5 s del taller cada día hasta que llegue.")],
    d(2027, 2, 2): [("V02", ""), ("E03", ""), ("E07", "Los dos vendedores, la L200 y las cosas reales de un asado para 15 (sin fuego ni comida en el salón)."), ("D04", "Si ya llegó el repuesto: la caja que se abre y la etiqueta con la fecha.")],
    d(2027, 2, 10): [("D05", "Con un electricista matriculado (matrícula a la vista) en una cochera real."), ("V17", ""), ("E15", "Plan B de la colaboración del 20/2.")],
    d(2027, 2, 11): [("V06", "Salida aparte, por la mañana: un campo o corralón con permiso (no entra en el bloque del salón).")],
    d(2027, 2, 15): [("D19b", "Se graba el mismo día, en una toma.")],
    d(2027, 2, 16): [("D27", ""), ("V08", ""), ("E23", "Vendedor 2 con los carteles VERDADERO y FALSO; cortes cortos de los videos anteriores de cada mito.")],
    d(2027, 2, 23): [("—", "Grabación de banco para marzo (4 piezas, en el salón y el estacionamiento): D25 'En la ciudad gasta poquito' (se reusan las tomas de la H6 en el centro y en ruta grabadas el 2/2), V03 ORA 05, V04 ORA 03 y E13 'La prueba del silencio'. D10 'La prueba de la tierra' necesita un camino de tierra: va en una salida aparte en marzo.")],
}

# ---------------------------------------------------------------- tareas por día (fecha → [(responsable, tarea)])
T = {}


def tarea(fecha, resp, texto):
    T.setdefault(fecha, []).append((resp, texto))


# Puesta a punto (antes del primer reel)
tarea(d(2026, 11, 27), "Dueño", "Confirmar la fecha de la inauguración, la dirección nueva y si el local viejo cierra. Este calendario la pone el sábado 19/12 (noche VIP el viernes 18): si cambia, se corren juntas las filas marcadas 'Inauguración'.")
tarea(d(2026, 11, 27), "Dueño", "Pedido por escrito a la importadora (Grupo Antelo): unidades de exhibición y de prueba para la inauguración, un directivo en el acto, una condición comercial de lanzamiento para enero y el cupo 2027.")
tarea(d(2026, 11, 27), "Dueño", "Nombrar responsables: persona de contenido, vendedor 1 y vendedor 2 (los que aparecen en cámara), primer contacto de WhatsApp y Administración (precios y legal).")
tarea(d(2026, 11, 27), "Contenido", "Corregir lo que un comentario puede marcar: aviso del Eado en Mercado Libre ('215 cv' → motor a nafta de 101 HP y eléctrico de 212 HP; 'cámara de retroceso' → cámara 360 con dashcam; 'taller autorizado' → sacarlo hasta confirmarlo con Changan); ficha de la H6 en la web ('6 km/l' → 5,6 L/100 km mixto según la marca); fichas con '1.5 cc' → 1.5 L; ficha del ORA 03 vacía; Jolion cargado dos veces; fotos llamadas 'ChatGPT Image' (reemplazarlas por fotos reales); descripción del video EV/PHEV/HEV en TikTok ('Y uno de ellos nunca se enchufa').")
tarea(d(2026, 11, 27), "Contenido", "Comprar el kit: micrófono corbatero inalámbrico doble, trípode, luz LED con difusor y soporte de celular para auto.")
tarea(d(2026, 11, 28), "Primer contacto", "WhatsApp Business: catálogo con un producto por modelo, bienvenida y ausencia, respuestas rápidas (cuota con legal, turno de prueba, usado, cómo llegar, horario) y una etiqueta por palabra clave.")
tarea(d(2026, 11, 30), "Contenido", "Línea de base: seguidores, alcance de los últimos 30 días y % de Córdoba en Instagram y TikTok, y consultas por semana. Contra eso se mide todo.")
tarea(d(2026, 11, 28), "Contenido", "Exportar y clasificar los 142 comentarios del video EV/PHEV/HEV de TikTok y los de Instagram: precio, técnica, opinión, de Córdoba o no. La pregunta más repetida es el 'Respuesta a @' del 11/1.")
tarea(d(2026, 11, 28), "Contenido", "Perfil de Instagram: bio con 'Concesionario oficial en Córdoba', link de WhatsApp con el código BIO, historias destacadas (Modelos, Cómo comprar, Taller, Ubicación).")
tarea(d(2026, 11, 28), "Administración", "Planilla de consultas: fecha, nombre, palabra clave, modelo, A/B/C (A = quiere comprar en 30 días), vendedor, turno, venta.")
tarea(d(2026, 12, 1), "Administración + Contenido", "Publicar la página valparaisomotors.com.ar/condiciones (la nombra el legal de cada pieza con precio): razón social, CUIT y domicilio; y por cada oferta, vigencia (desde, hasta, en Córdoba), stock si es limitado, TNA, CFTEA y condiciones. Tiene que estar antes del 2/12 a las 19:30, cuando sale el primer video con precio. Cada oferta nueva se carga ahí antes de publicarla.")
tarea(d(2026, 12, 1), "Administración", "Hoy, para los videos de esta semana: 1) el total para llevarse la Haval H6 PRO HEV, línea por línea (lista, flete y preentrega, inscripción y formularios estimados, gestoría y sellados si se cobran); 2) el precio final de los 5 autos del video del viernes (ORA 03, Jolion HEV, L200, ORA 05 HEV, Easy 3); 3) para el 2/12, las dos líneas de financiación vigentes para la Deepal S05 con cuota, TNA y CFTEA, con un anticipo redondo.")
tarea(d(2026, 12, 1), "Dueño", "Decidir si se publica el flete y la preentrega (el video de mañana los muestra). Si no, mañana sale D06 y el del total queda para cuando se decida: un total a medias no sirve.")
tarea(d(2026, 11, 30), "Administración", "Pedir al abogado la revisión de la placa legal (precio en pesos, precio sin impuestos nacionales, TNA, CFTEA, vigencia) y de la autorización de imagen para clientes e invitados.")
# Inauguración (Día D = sáb 19/12)
tarea(d(2026, 12, 1), "Dueño", "Inauguración: elegir un beneficio directo para quien compre en enero (service bonificado o un accesorio, con vigencia y stock). Recomendado en vez de un sorteo.")
tarea(d(2026, 12, 1), "Contenido", "Inauguración: preparar el Perfil de Google para la mudanza (2 administradores, exportar reseñas, fotos del cartel instalado para la reverificación).")
tarea(d(2026, 12, 2), "Contenido", "Plantillas de edición en CapCut: subtítulos palabra por palabra, colores de marca, placa legal y placa final con el logo.")
tarea(d(2026, 12, 3), "Dueño", "Inauguración: cotizar catering, sonido, fotógrafo y video para la noche VIP y el día abierto.")
tarea(d(2026, 12, 4), "Dueño", "Inauguración: lista cerrada de invitados VIP (clientes de los últimos 2–3 años, flotas y pymes, importadora, ACARA regional, prensa local, referentes).")
tarea(d(2026, 12, 2), "Contenido", "Anuncios: armar A1 con objetivo Mensajes (abre WhatsApp), ubicación 'personas que viven en' 30 km alrededor del salón, USD 10 por día desde el 3/12. Creatividades: solo los videos con precio y una persona (el del total de hoy, el del Eado del 3/12, el de stock del 4/12). Sin videos educativos ni sin cara.")
tarea(d(2026, 12, 4), "Contenido", "Anuncios: armar A5 (Google, 'modelo + Córdoba', USD 5 por día desde el 14/12).")
tarea(d(2026, 12, 5), "Dueño", "Inauguración: mandar las invitaciones VIP por WhatsApp, una por una, con nombre (no difusión masiva).")
tarea(d(2026, 12, 3), "Contenido", "Anuncios: arranca A1 (USD 10 por día). Cada conversación se carga en la planilla con su palabra clave y A/B/C.")
tarea(d(2026, 12, 7), "Vendedores", "Conseguir para el 10/12 un cliente que venga a tasar su usado y acepte salir en el video (autorización firmada). Si no hay, alguien del equipo, y se dice.")
tarea(d(2026, 12, 9), "Dueño", "Inauguración: mandar el kit de prensa a medios de Córdoba con un dato que sea noticia (unidades entregadas de un modelo, taller preparado para alta tensión, cargadores en el local o una financiación). 'Abrimos un local más grande' solo no es noticia.")
tarea(d(2026, 12, 9), "Contenido", "Inauguración: check-in con QR que abre WhatsApp con 'Vengo a la inauguración' y carteles de 'este evento se filma'.")
tarea(d(2026, 12, 11), "Contenido", "Anuncios: arranca A2 (inauguración, personas a 15–20 km del local nuevo, mensajes a WhatsApp con código ABRIMOS, USD 10 por día hasta el sábado 19 a las 18 h).")
tarea(d(2026, 12, 11), "Dueño", "Inauguración: cartel 'Nos mudamos' en el local viejo con la dirección nueva y un QR a Google Maps.")
tarea(d(2026, 12, 12), "Administración", "Inauguración: avisar la mudanza a marcas, bancos, aseguradoras y directorios.")
tarea(d(2026, 12, 14), "Vendedores", "Inauguración: ensayo de las pruebas de manejo (recorrido fijo de 30 min, licencia, alcoholemia cero, planilla de turnos).")
tarea(d(2026, 12, 14), "Contenido", "Anuncios: arranca A5 en Google (USD 5 por día).")
tarea(d(2026, 12, 15), "Dueño + Contenido", "Decisión con datos de las dos primeras semanas: consultas por palabra clave cada 1.000 vistas, y costo por conversación de A1. Comparar los de plata (FINAL, STOCK, SALON, CUOTA, TASACION, EADO) contra los educativos (TIPO, PAPELES, PLUS). Si los de plata traen más, desde el 16/12 cada semana lleva un total escrito o una cuota, un stock con precio el viernes y una tasación cada 15 días, y salen las piezas educativas más débiles (se eligen ese día con los números). Si ninguno trajo consultas, el problema es la distribución: subir A1 antes de cambiar más videos.")
tarea(d(2026, 12, 16), "Dueño", "Inauguración: brief con todo el equipo (roles, horarios, qué se filma, quién atiende WhatsApp).")
tarea(d(2026, 12, 17), "Primer contacto", "Inauguración: guardia reforzada de WhatsApp desde hoy hasta el lunes 21.")
tarea(d(2026, 12, 18), "Todos", "NOCHE VIP (lista cerrada): 14:00 armado, autos en posición, prueba de sonido, QR y autorizaciones de imagen impresas · 19:30 recepción y firma de autorizaciones (alcohol solo para mayores que no manejan) · 20:15 palabras del dueño (3 min) y de la importadora (3 min), con el dato-noticia · 20:30 corte de cinta y foto oficial · 20:45 recorrido en grupos: salón, taller, entrega · 21:00 los vendedores toman turnos de prueba para los días siguientes (nadie maneja esta noche) · 22:30 cierre; foto y texto a la prensa.")
tarea(d(2026, 12, 18), "Primer contacto", "Recordatorio a los invitados por WhatsApp a las 10:00, con la dirección y un mapa.")
tarea(d(2026, 12, 19), "Contenido", "8:00 Mudanza digital, en este orden: web (contacto, pie, mapa y 'nos mudamos'), Perfil de Google (editar la dirección del perfil existente, NO crear otro, y reverificar), publicación 'nos mudamos' con fotos reales, bio y ubicación de Instagram y Facebook, dirección de los avisos de Mercado Libre.")
tarea(d(2026, 12, 19), "Todos", "DÍA ABIERTO: 8:30 brief (1 asesor cada 3–4 autos, 2–3 personas en las pruebas, guardia de WhatsApp, 1 supervisor) · 10:00 apertura con check-in por QR · 11:00 vivo de 30–45 min por el salón en Instagram y TikTok (otro vendedor contesta el chat) · 11 a 17 pruebas de manejo SOLO con turno, en franjas de 30 min; el que llega sin turno se agenda para otro día · 12 a 15 actividad para chicos y comida · 18:00 cierre · 18:30 cargar check-ins y consultas con su letra A/B/C y mandar un gracias a todos.")
tarea(d(2026, 12, 21), "Primer contacto + Vendedores", "Inauguración: seguimiento de cada consulta del evento (check-ins, turnos y mensajes), por teléfono o WhatsApp, hoy y mañana: que ninguna pase de 72 horas sin respuesta.")
tarea(d(2026, 12, 21), "Contenido", "Inauguración: actualizar directorios, Mercado Libre y WhatsApp Business con la dirección nueva.")
tarea(d(2026, 12, 21), "Vendedores", "Desde hoy, en cada entrega y service: QR para dejar una reseña en Google + WhatsApp a las 48 h con el link directo, a todos los clientes y sin premio. Responder todas en 48 h.")
tarea(d(2026, 12, 22), "Contenido", "Inauguración: juntar las notas de prensa publicadas y compartirlas en historias.")
for n, f in ((7, d(2026, 12, 26)), (14, d(2027, 1, 2)), (30, d(2027, 1, 18)), (60, d(2027, 2, 17))):
    tarea(f, "Contenido", f"Mudanza en Google (día {n} después): buscar el local en Maps, revisar que no haya un pin viejo o duplicado y que la dirección nueva esté publicada.")
# Enero y febrero
tarea(d(2026, 12, 28), "Dueño + Administración", "Confirmar por escrito la promo de apertura de enero (condición, modelos, inicio 4/1, fin y stock). Si no hay condición: el reel del 4/1 pasa a 'Enero en el local nuevo: tasación de tu auto en el día y prueba de manejo con turno', sin descuento.")
tarea(d(2026, 12, 30), "Administración", "Listas de precios de enero antes del 4/1: placas, carrusel del 8/1, avisos de Mercado Libre, respuestas rápidas de WhatsApp y anuncios.")
tarea(d(2026, 12, 30), "Contenido", "Anuncios de enero: preparar A1b (USD 20 por día), A3 (retargeting de los que vieron el 50–95 % de los reels o interactuaron, a 50 km, USD 5 por día, con placas de precio de 6–8 s) y A4 (promoción del mejor reel de la semana, USD 3 por día).")
tarea(d(2027, 1, 4), "Contenido", "Anuncios: arrancan A1b, A3 y A4. Se apaga A1.")
tarea(d(2027, 1, 11), "Contenido", "Anuncios: arranca A6, prueba de formulario contra WhatsApp (USD 6 por día, hasta el 7/2). Gana el canal con menor costo por turno que asiste.")
tarea(d(2027, 1, 13), "Dueño", "Cupo 2027: qué unidades llegan y cuándo (cambia qué modelos se empujan en febrero).")
tarea(d(2027, 1, 18), "Dueño + Contenido", "Revisión de 30 días de la inauguración: consultas, turnos, ventas por palabra clave y por canal. Si entretener trae vistas pero no consultas de Córdoba, pasar 5–10 puntos a educar y vender.")
tarea(d(2027, 2, 1), "Contenido", "Anuncios: A1b pasa a USD 10 por día (febrero cae ~37 % contra enero).")
tarea(d(2027, 2, 1), "Dueño", "Colaboración con un creador cordobés (por ejemplo, Mauro Osorio): contactarlo, preguntar si cobra y si trabaja con otra concesionaria. Si hay pago o canje, se marca como colaboración pagada. Si no se cierra antes del 13/2, el 20/2 sale el plan B.")
tarea(d(2027, 2, 10), "Contenido", "Anuncios: cerrar la prueba A6 y quedarse con el canal ganador.")
tarea(d(2027, 2, 15), "Dueño", "Expoagro (9 al 12/3): decidir si se va con la L200 y la H7.")
tarea(d(2027, 2, 17), "Dueño + Contenido", "Revisión de 60 días y plan de marzo: qué palabra clave trajo más ventas, qué formato retuvo más a 3 s y qué se repite en marzo.")
tarea(d(2027, 2, 26), "Contenido", "Dejar editadas las 4 piezas grabadas el 23/2, para la primera semana de marzo.")

# ---------------------------------------------------------------- lo que pasa en Córdoba
EVENTOS = {
    d(2026, 12, 18): "Vence el aguinaldo · terminan las clases en Córdoba · NOCHE VIP",
    d(2026, 12, 19): "INAUGURACIÓN: DÍA ABIERTO",
    d(2027, 1, 6): "Reyes (no es feriado) · mañana arranca el Festival de Jesús María (7 al 17/1)",
    d(2027, 1, 23): "Arranca el Festival de Cosquín (hasta el 31/1)",
    d(2027, 2, 6): "Cosquín Rock (6 y 7/2) · fin de semana largo de Carnaval (6 al 9/2)",
    d(2027, 2, 14): "San Valentín",
}


def contexto(f):
    partes = []
    if f in FERIADOS:
        partes.append(FERIADOS[f])
    if f in MEDIO_DIA:
        partes.append(MEDIO_DIA[f])
    if f in EVENTOS:
        partes.append(EVENTOS[f])
    if f < DIA_D and f != VIP:
        partes.append(f"Inauguración: faltan {(DIA_D - f).days} días")
    if d(2027, 1, 7) <= f <= d(2027, 1, 17):
        partes.append("Festival de Jesús María")
    if d(2027, 1, 24) <= f <= d(2027, 1, 31):  # el 23 ya dice 'Arranca el Festival de Cosquín'
        partes.append("Festival de Cosquín")
    if f.weekday() == 0 or f == INICIO or f.day == 1:  # la nota del mes, solo al empezar la semana o el mes
        if f.month in (11, 12) and f < DIA_D:
            partes.append("Diciembre es el mes más flojo del año: muchos pasan la compra a enero. Se construye público para la inauguración")
        elif f.month == 12 or (f.month == 1 and f.day < 4):
            partes.append("Fiestas y vacaciones: mucha gente en la ruta")
        elif f.month == 1:
            partes.append("Enero: el pico del año (casi el triple de patentamientos que diciembre)")
        elif f.month == 2:
            partes.append("Febrero: la venta cae ~37 % contra enero; menos pauta y grabar para marzo")
    return " · ".join(dict.fromkeys(partes))


# Datos para las historias de los días sin publicación (se rotan)
DATOS_HISTORIAS = ["EADO-3", "ORA05-4", "H7-1", "DEEPAL-6", "JMEV-1", "CS55-1", "H6-1", "ORA03-5", "TANK-1", "L200-1",
                   "EADO-7", "ORA05-6", "H7-7", "DEEPAL-1", "OUT-1", "JOLION-3", "EADO-9", "H6-4", "CS55-5", "JMEV-4"]


# ---------------------------------------------------------------- una palabra clave por publicación y su pedido de compartir
# (así se sabe qué video trajo cada consulta; el mensaje automático de la palabra se carga el 28/11)
CODIGO = {"CAR1": "TIPO", "D26": "PAPELES", "D28": "PLUS", "V01": "EADO", "D06": "LUZ", "V12": "ABRIMOS",
          "PF1": "FINAL", "ST1": "STOCK", "ST2": "SALON", "CU1": "CUOTA", "TA1": "TASACION", "V13": "TURNO", "D18": "AGUINALDO", "E18": "FIESTA", "D23": "AUXILIO", "E06": "VALIJAS", "D11": "RUTA",
          "E27": "COSTO", "D29": "BATERIA", "V11": "APERTURA", "E09": "JESUSMARIA", "V14": "CS55", "CAR2": "PRECIOS", "E02": "CAFE",
          "D19a": "PREGUNTA", "D02": "ENCHUFE", "V15": "EASY", "E25": "MEDIMOS", "D21": "TASA", "D24": "RINDE", "E10": "COSQUIN",
          "V19": "OUTLANDER", "D13": "TOTAL", "D22": "HIBRIDO", "V16": "S05", "E01": "ORA05", "E12": "CORDOBES", "D03": "CHINO",
          "V21": "PESOS", "E07": "ASADO", "D04": "REPUESTO", "V02": "H6", "E03": "H7", "D19b": "DUDA", "D05": "CARGA", "V06": "L200",
          "E28": "SIERRAS", "V17": "JOLION", "D27": "MARCA", "V08": "EMPRESA", "E23": "MITOS"}
COMPARTIR = {
    "D26": "Mandáselo a quien está por dejar una seña.",
    "D28": "Mandáselo a quien está mirando este auto.",
    "D01": "Mandáselo a quien no sabe si cambiar el auto ahora o en enero.",
    "D06": "Mandáselo a quien dice que la luz le va a salir más cara que la nafta.",
    "E08": "Mandáselo a quien vive en un departamento con cochera.",
    "D18": "Mandáselo a quien está por cobrar el aguinaldo.",
    "D23": "Mandáselo a quien sale de vacaciones con un auto nuevo.",
    "D11": "Mandáselo a quien sale a la ruta este verano.",
    "D02": "Mandáselo a quien no se decide entre enchufe y nafta.",
    "D21": "Mandáselo a quien está por sacar un crédito 'tasa 0'.",
    "D24": "Mandáselo a quien cree que va a hacer los kilómetros del folleto.",
    "D13": "Mandáselo a quien está comparando avisos de autos.",
    "D22": "Mandáselo a quien quiere un enchufable y no tiene cochera.",
    "D03": "Mandáselo a quien todavía dice '¿un auto chino?'.",
    "D04": "Mandáselo a quien tiene miedo de quedarse sin repuestos.",
    "D05": "Mandáselo a quien cree que para cargar un auto hay que hacer una obra.",
    "D27": "Mandáselo a quien tiene esta duda antes de comprar.",
}
for _i, (_f, _h, _fmt, _gid, _ex) in enumerate(PUBLICA):
    if _gid in CODIGO:
        _ex.setdefault("codigo", CODIGO[_gid])
    if _gid in COMPARTIR:
        _ex.setdefault("compartir", COMPARTIR[_gid])

PALABRAS_DEL_CALENDARIO = " · ".join(f"{_ex['codigo']} ({_f.strftime('%d/%m')})" for _f, _h, _fmt, _gid, _ex in PUBLICA if _ex.get("codigo"))
T.setdefault(d(2026, 11, 28), []).insert(0, ("Contenido", "Palabra clave → mensaje automático (ManyChat u otra): cada palabra del calendario manda un mensaje con 2 botones que abren WhatsApp con el mensaje ya escrito. Probarlo desde una cuenta que no sigue (llega a Solicitudes). Hay una palabra por publicación (la lista completa está al final de esta celda), así se sabe qué video trajo cada consulta. Cargar cada una antes de su día. PALABRAS: " + PALABRAS_DEL_CALENDARIO + "."))
