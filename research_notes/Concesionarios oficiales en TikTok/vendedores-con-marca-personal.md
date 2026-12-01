# Vendedores de concesionarios oficiales con marca personal en TikTok (EE. UU., Canadá, Reino Unido, Australia y Nueva Zelanda)

> **Método (01/12/2026):**
> - Perfiles y videos medidos con `curl` (User-Agent "Mozilla/5.0 (compatible; research-script/1.0)"), sin iniciar sesión ni usar intermediarios. Páginas guardadas en `research_notes/Concesionarios oficiales en TikTok/raw_vendedores/` (`perfiles*/`, `videos/`, `vtt/`, `prensa/`).
> - Lectura con scripts propios fuera de esa carpeta, corridos con `python3 -I`: `perfiles.py`, `videos.py` y `tabla.py` en el scratchpad de la sesión (`.../scratchpad/vend_scripts/`).
> - Video: datos del JSON `__UNIVERSAL_DATA_FOR_REHYDRATION__` → `webapp.video-detail` → `itemStruct` (statsV2, video.duration, desc, author). En todos los videos de las tablas, `itemStruct.id` coincide con el número de la URL. Fecha = (ID del video >> 32) en segundos Unix (UTC).
> - Gancho: primera frase de los subtítulos automáticos en inglés (WebVTT de `subtitleInfos`). Si no hay subtítulos, se pone la leyenda y se aclara.
> - Concesionario: confirmado por la bio del perfil, por la ubicación etiquetada en el video (`poi`) o por prensa. Si no se pudo confirmar, se dice.
> - "C+G/1.000" = (compartidos + guardados) × 1.000 ÷ reproducciones.
> - La búsqueda interna de TikTok pide sesión: la muestra son los videos que aparecieron en buscadores y en notas de prensa. **No es un ranking de todo TikTok.**
> - Lo que viene de un resumen del buscador y no de una página abierta va marcado "(resumen de búsqueda)".

## 1. ¿Quiénes son los vendedores de concesionarios oficiales con más seguidores y videos más vistos? (sin contar a los 4 ya medidos)

### Takeaway
Encontré 9 personas nuevas con el concesionario oficial confirmado (por bio, por la ubicación del video o por prensa). Las más grandes son **Keshawn (@lifewithkey_, Lexus of Tacoma, 766.466 seguidores)**, **Sean Thompson (@seanthompson864, Calavan Kia, 538.382)** y **Doug Horner (@benzsandbowties, gerente general de ventas de Mercedes-Benz of North Olmsted, 283.867)**. BigMoosh (@raffimoosh, 367.924) se presenta como vendedor, pero no pude confirmar su concesionario. No encontré ningún vendedor individual de Reino Unido, Australia, Nueva Zelanda o Canadá con una cuenta activa y medible: los tres candidatos que aparecieron en prensa tienen la cuenta dada de baja.

### Cited Findings

**Cuentas nuevas con concesionario oficial confirmado (perfil medido el 01/12/2026)**

| Cuenta | Quién y dónde | Cómo se confirmó | Seguidores | Me gusta | Videos | Bio (resumida) |
|---|---|---|---|---|---|---|
| [@lifewithkey_](https://www.tiktok.com/@lifewithkey_) | Keshawn, vendedor de Lexus | La leyenda de su video medido lleva [#LexusOfTacoma](https://www.tiktok.com/@lifewithkey_/video/7668362483450645767); [Daily Dot](https://www.dailydot.com/news/luxury-car-salesman-surprised/): "Keshawn, who works for Lexus". Antes vendía usados ([Daily Dot](https://dailydot.com/news/luxury-vs-used-cars/)) | 766.466 | 22.409.045 | 2.942 | "Selling cars the right way", mail de una agencia de representación (Slogan Social) |
| [@seanthompson864](https://www.tiktok.com/@seanthompson864) | Sean Thompson, "Sean the Salesman", **Calavan Kia** (Lithia Springs/Douglasville, Georgia) | Bio + ubicación etiquetada "Calavan Kia 1301 Thornton Rd" en [este video](https://www.tiktok.com/@seanthompson864/video/7505397750566014238) | 538.382 | 15.803.395 | 330 | "Sean the Salesman! Calavan Kia 1301 Thornton Road Lithia Springs, GA"; el link de la bio es un formulario de Google |
| [@benzsandbowties](https://www.tiktok.com/@benzsandbowties) | Doug Horner, **gerente general de ventas** (no vendedor) de **Mercedes-Benz of North Olmsted** (Ohio) | Bio + ubicación etiquetada en 4 videos + [CBT News](https://www.cbtnews.com/doug-benzandbowties-horners-guide-to-creating-an-authentic-and-effective-social-media-presence/) | 283.867 | 9.259.374 | 1.765 | "Car Sales / Behind The Scenes / Luxury Dealership Life / GSM Mercedes-Benz of North Olmsted / Work With Me" |
| [@chas_1942](https://www.tiktok.com/@chas_1942) | Charlie Foster, **John Sinclair Nissan** (Cape Girardeau, Missouri) | Ubicación etiquetada en 5 videos + [CBT News](https://www.cbtnews.com/auto-marketer-charlie-fosters-advice-to-salespeople-if-you-can-do-one-thing-today-go-make-a-tiktok/) ("Senior Marketing and Sales Consultant") | 49.539 | 1.849.676 | 1.349 | "I'm just an old car guy" |
| [@eldest_millennial](https://www.tiktok.com/@eldest_millennial) | Andrew Allan Hiers, cantante de ópera, vendedor en **Boniface Hiers Chrysler Dodge Jeep Ram** (Cocoa, Florida) desde enero de 2026 | Ubicación etiquetada en 3 videos + [Washington Post vía Spokesman-Review](https://www.spokesman.com/stories/2026/mar/06/his-opera-career-stalled-now-hes-a-car-salesman-an) | 37.592 | 1.421.585 | 347 | Sobre ópera, no sobre autos; cuenta verificada |
| [@vincierge](https://www.tiktok.com/@vincierge) | Raul Tomsa, "Vincierge", asesor comercial en **Motor Werks** (grupo con Porsche) después de 10 años como gerente | [CBT News](https://www.cbtnews.com/raul-tomsa-brings-management-experience/) | 9.939 | 130.574 | 441 | "Raul Tomsa" + mail |
| [@marcarzz_](https://www.tiktok.com/@marcarzz_) | "DancingCarSalesman", ex bailarín profesional, **Honda West** (Las Vegas) | Bio ("I sell HONDAs @ Honda West in Las Vegas, NV") + ubicación etiquetada en [su video](https://www.tiktok.com/@marcarzz_/video/7328433534396337450) | 9.157 | 506.361 | 346 | — |
| [@hopedealswheels](https://www.tiktok.com/@hopedealswheels) | Hope, vendedora de **Chevrolet** | Motor1 la presenta como vendedora de un concesionario Chevrolet (resumen de búsqueda); una leyenda suya invita a Midpoint Chevrolet GMC, Rocky Mount, Virginia (resumen de búsqueda) | 7.879 | 669.761 | 51 | "Hope" |
| [@isabelonthelot](https://www.tiktok.com/@isabelonthelot) | Isabel, vendedora bilingüe de **Hardy Chevrolet** (norte de Georgia) | Bio | 1.613 | 20.884 | 20 | "Car Sales / New/Pre-owned / Bilingual / Hardy Chevrolet North Ga" |
| [@jakesellskia](https://www.tiktok.com/@jakesellskia) | Jake, **Archer Kia** (Houston) | Bio + [Motor1](https://www.motor1.com/news/789258/kia-top-salesman/) (dice ser el "number one Kia salesman" de su distrito) | 725 | 11.413 | 17 | "Starting my content journey!" |

**Cuentas con números grandes pero sin concesionario oficial confirmado (no usarlas como modelo sin verificar)**

| Cuenta | Qué se sabe | Seguidores | Me gusta | Videos |
|---|---|---|---|---|
| [@raffimoosh](https://www.tiktok.com/@raffimoosh) | "BigMoosh". [Daily Dot](https://www.dailydot.com/news/car-salesman-illegal-sales-tactic/) lo llama "Car Salesman Big Moosh", pero no nombra concesionario. Sus videos solo etiquetan "Los Angeles County". Bio: "Dealership buffoonery" + mail de la misma agencia que Keshawn | 367.924 | 42.505.638 | 815 |
| [@jrodsellscars](https://www.tiktok.com/@jrodsellscars) | Joseph Rodriguez: "I SELL CARS IN NEW JERSEY". No nombra concesionario; mucho contenido de créditos aprobados | 64.998 | 4.538.007 | 1.679 |
| [@stephaniebristowxo](https://www.tiktok.com/@stephaniebristowxo) | Stephanie Bristow, Georgia ("Your car sales bestie"). Fue invitada a un podcast sobre vender autos en redes ([I'm A Car Chick, 12/09/2025](https://chicksincharge.transistor.fm/s6/29)) | 7.897 | 1.194.450 | 381 |
| [@chelseyinsales](https://www.tiktok.com/@chelseyinsales) | "your automotive bestie"; la bio no dice el concesionario | 7.003 | 293.291 | 61 |

**Los 4 ya medidos, perfil vuelto a medir el 01/12/2026**

| Cuenta | Seguidores | Me gusta | Videos | Novedad |
|---|---|---|---|---|
| [@russflipswhips](https://www.tiktok.com/@russflipswhips) | 795.435 | 41.939.470 | 2.009 | La bio de hoy ya no habla de Biondi Lincoln: "I teach car sales pros how the phone in your hand can turn into more consistent car deals", con link a su empresa de capacitación |
| [@benzblogger](https://www.tiktok.com/@benzblogger) | 194.055 | 14.894.320 | 2.997 | "Mercedes-Benz Salesperson / MB of Atlanta NE" |
| [@andrea.sells.cadillac](https://www.tiktok.com/@andrea.sells.cadillac) | 181.748 | 4.391.490 | 461 | Video nuevo medido: [la llamada recreada, 3,9 millones](https://www.tiktok.com/@andrea.sells.cadillac/video/7509676335309147434) (ver sección 2) |
| [@jj_muratore](https://www.tiktok.com/@jj_muratore) | 15.224 | 781.454 | 444 | "Toyota Sales Specialist / Toyota of Huntington Beach" |

**Candidatos de prensa que no se pudieron medir**
- **Tito Suave**, vendedor de **Gettel Nissan** (Sarasota, Florida), con 548.300 seguidores según Insider/Yahoo en 2023 (resumen de búsqueda: Yahoo devolvió 403). No encontré su cuenta: `@titosuave` y `@tito.suave` son cuentas vacías.
- **Jeremy Raaymaker**, "Baddie in a Benz", de **Mercedes-Benz Country Hills** (Calgary, Canadá) ([CBT News, 22/07/2025](https://www.cbtnews.com/mercedes-benz-country-hill-specialist-jeremy-raaymaker-uses-humor-social-media-to-boost-sales/); [CBT News, 22/10/2026](https://www.cbtnews.com/jeremy-raaymaker-brings-baddie-in-a-benz/)). Ninguna de las dos notas da su cuenta de TikTok, y las que probé no son de él.
- **Matt Hogan**, vicepresidente de **Infiniti North Miami** y de **Palm Beach Mitsubishi** (directivo, no vendedor): unos 40.000 seguidores entre TikTok, Facebook e Instagram ([CBT News, 17/08/2026](https://www.cbtnews.com/social-media-to-generate-1000-leads-a-month/)). No encontré su cuenta.
- **Dados de baja.** La página de TikTok responde "no existe" (statusCode 10221) para estas cuentas, y "no disponible" para sus videos:
  - [@kudoscarsales](https://dailydot.com/news/what-car-salesman-does-after-you-buy): vendedor canadiense, 167.000 vistas con "qué hace un vendedor después de que decís que sí".
  - @theyycdealer: vendedor de Hyundai, 1,3 millones de vistas con una prueba de manejo de un Elantra N ([Daily Dot](https://dailydot.com/news/hyundai-elantra-n-test-drive)).
  - @ashxautos: vendedora del Reino Unido.
  - @kyleatvaden_: Vaden Nissan, Georgia ([Daily Dot](https://dailydot.com/car-salesman-slams-haggling-customers)).
  - @toyota4sale: las llaves de repuesto apiladas ([Car Dealership Guy](https://news.dealershipguy.com/p/toyota-salesman-goes-viral-after-exposing-pile-of-undelivered-spare-keys-2025-06-17)).
- **Descartados por la regla del caso:**
  - [@robbthecarguy](https://www.tiktok.com/@robbthecarguy) (221.909 seguidores): su bio es de Volusia Motors, una agencia de usados de DeLand, Florida, no de un oficial.
  - @keys.approvals (Ali): lo despidieron, según él después de un video con 10,8 millones de vistas ([Daily Dot](https://www.dailydot.com/news/nissan-leaf-least-sellable-car/)).
  - @carsandkeys: ex vendedor de Chevrolet en 2011 ([Daily Dot](https://dailydot.com/chevrolet-car-sales)).
  - @tgotyourkeys (Tianna Mick, 18.008 seguidores): hoy es capacitadora ("Automotive Trainer & Speaker").
- **Cuentas de concesionario, no de una persona (contexto):**
  - [@aspleymazda](https://www.tiktok.com/@aspleymazda) (Brisbane, Australia): 76.556 seguidores, 641 videos.
  - [@artmoehnchevrolet](https://www.tiktok.com/@artmoehnchevrolet) (Jackson, Michigan): 18.674 seguidores.

### Inferences
- Las cuentas grandes de vendedores de oficiales están casi todas en EE. UU. y en marcas masivas o de lujo (Kia, Nissan, Lexus, Mercedes, Cadillac, Lincoln). No apareció ninguna de marcas chinas ni de Mitsubishi. La única relación con Mitsubishi es un directivo (Matt Hogan, Palm Beach Mitsubishi) cuya cuenta no encontré.
- Dos de las cuentas más grandes (Keshawn y BigMoosh) tienen representante comercial y hacen publicidad paga (Keshawn con Edmunds). Ya funcionan como creadores que además venden. Las de Sean, Charlie, Andrew y Hope siguen siendo de vendedores con el concesionario en la bio o en la ubicación.
- Varias cuentas virales desaparecieron en uno o dos años: Kudos, YYC Dealer, Ash, Kyle at Vaden, Cars 4 Sale y Ali (despedido). El riesgo de que la cara se vaya y se lleve el canal es real.

### Gaps
- No pude confirmar el concesionario de BigMoosh, de Joseph Rodriguez, de Stephanie Bristow ni de Chelsey.
- No encontré vendedores individuales activos y medibles en el Reino Unido, Australia, Nueva Zelanda ni Canadá. Los candidatos canadienses y británicos de la prensa tienen la cuenta dada de baja, y en Australia solo aparecieron cuentas de concesionario.
- El 548.300 de Tito Suave sale de un resumen de búsqueda de 2023; no encontré su cuenta.

## 2. Números verificados por persona: 5 a 15 videos con vistas, me gusta, comentarios, compartidos, guardados, duración, fecha y gancho

### Takeaway
Medí 54 videos de 9 cuentas: 46 de personas nuevas y 1 nuevo de Andrea. Los picos son:
- **6,0 y 5,6 millones** (BigMoosh, sketches de negociación y financiación, temas excluidos);
- **3,9 millones** (Andrea, una llamada recreada);
- **3,6 millones** (Keshawn, la historia de una clienta);
- **2,1 millones** (Sean, un meme que no habla de autos);
- **1,4 millones** (el vendedor que baila en Honda West);
- **1,3 millones** (Andrew, un Corvette cantado en ópera).

El de Andrew es el que más se comparte y se guarda de toda la muestra: **59,1 cada 1.000**.

### Cited Findings
Columnas: Vistas (link al video) | Me gusta | Comentarios | Compartidos | Guardados | C+G/1.000 | Duración | Fecha | Formato | Gancho (primera frase hablada, o la leyenda si no hay subtítulos).

**Keshawn, [@lifewithkey_](https://www.tiktok.com/@lifewithkey_) (Lexus of Tacoma)**

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|
| [3.600.000](https://www.tiktok.com/@lifewithkey_/video/7322930491819035906) | 637.700 | 1.885 | 1.321 | 33.715 | 9,7 | 80 s | 11/01/2024 | Historia de una clienta, a cámara (le pidió saber qué productos le dejan comisión para comprárselos) | "I know I said this a lot, but you guys I love it here." |
| [1.500.000](https://www.tiktok.com/@lifewithkey_/video/7668362483450645767) | 78.700 | 2.988 | 2.726 | 3.774 | 4,3 | 91 s | 30/07/2026 | Lista de humor: "qué dice tu auto de vos" (versión mujeres) | "This is what the car you drive says about you ladies edition." |
| [1.500.000](https://www.tiktok.com/@lifewithkey_/video/7389744347186466056) | 20.100 | 219 | 755 | 4.109 | 3,2 | 29 s | 09/07/2024 | Publicidad paga (Edmunds), usados de menos de USD 20.000 (**excluido**: usados) | "Don't skip this." |
| [840.100](https://www.tiktok.com/@lifewithkey_/video/7632074115951693064) | 22.600 | 3.355 | 3.708 | 1.580 | 6,3 | 95 s | 23/04/2026 | Lista de humor con pantalla verde: "qué dice tu auto de vos" | "Here's what the car you drive says about you." |
| [513.900](https://www.tiktok.com/@lifewithkey_/video/7237908583566806280) | 26.400 | 934 | 3.422 | 2.470 | 11,5 | 70 s | 27/05/2023 | Pantalla verde burlándose de un modelo de otra marca (**excluido**: critica marcas) | Texto en pantalla: "it's time we talk about this beautiful ass monstrosity" |
| [189.700](https://www.tiktok.com/@lifewithkey_/video/7457330582398291218) | 13.900 | 128 | 181 | 1.459 | 8,6 | 83 s | 08/01/2025 | Sketch: cliente con cotizaciones de otros concesionarios (**excluido**: precio) | "Note to self, I need to cut my hair." (frase con doble sentido antes del sketch) |
| [127.900](https://www.tiktok.com/@lifewithkey_/video/7508079409493019912) | 5.107 | 121 | 97 | 481 | 4,5 | 92 s | 24/05/2025 | Detrás de escena: cómo cobra un vendedor | "Here's how car salesmen get paid at the dealership." |
| [106.900](https://www.tiktok.com/@lifewithkey_/video/7324796356273491201) | 7.165 | 97 | 25 | 282 | 2,9 | 82 s | 16/01/2024 | Detrás de escena: vender lujo vs. vender usados | "So I've been selling luxury cars for about a month now…" |
| [81.800](https://www.tiktok.com/@lifewithkey_/video/7410188913412705543) | 6.814 | 74 | 57 | 225 | 3,4 | 53 s | 02/09/2024 | Sketch de promoción (Labor Day) | "Note to self, I like it when she goes slow." (doble sentido) |
| [37.500](https://www.tiktok.com/@lifewithkey_/video/7403917242431311122) | 1.999 | 31 | 35 | 168 | 5,4 | 92 s | 17/08/2024 | Lista de autos de menos de USD 10.000 (**excluido**: usados) | "Here's a list of some cars that you can purchase at the dealership for under $10,000." |

**Sean Thompson, [@seanthompson864](https://www.tiktok.com/@seanthompson864) (Calavan Kia)**

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|
| [2.100.000](https://www.tiktok.com/@seanthompson864/video/7343649053143534891) | 310.100 | 1.159 | 10.200 | 61.988 | 34,4 | 35 s | 07/03/2024 | Meme: compañeros le dicen que es igual a un personaje de dibujos animados (no habla de autos) | "Hey, man, I know that's him right there." |
| [713.400](https://www.tiktok.com/@seanthompson864/video/7328419712277204267) | 55.100 | 786 | 2.037 | 4.419 | 9,0 | 32 s | 26/01/2024 | Sketch con las muletillas del vendedor ("I'm a car salesman, of course…") | "I'm a car salesman." |
| [171.000](https://www.tiktok.com/@seanthompson864/video/7505087262556753182) | 10.800 | 218 | 429 | 1.042 | 8,6 | 141 s | 16/05/2025 | Sketch de serie ("Hellcat Hell Naww"), con burla al físico de una clienta | "Goddamn big bitch step on my goddamn toe." |
| [134.300](https://www.tiktok.com/@seanthompson864/video/7511443626065431839) | 3.458 | **2.642** | 52 | 201 | 1,9 | 98 s | 02/06/2025 | Pregunta al público ("¿qué opinás de manejar un Kia?") + garantía de 10 años / 100.000 millas del tren motriz | "Hey, what's going on?" |
| [77.500](https://www.tiktok.com/@seanthompson864/video/7428260849682271519) | 3.427 | 118 | 65 | 156 | 2,9 | 139 s | 21/10/2024 | Sketch de cliente con presupuesto + teléfono en la leyenda | "Hey, how's it going?" |
| [74.700](https://www.tiktok.com/@seanthompson864/video/7363298897059499306) | 1.843 | 29 | 20 | 286 | 4,1 | 59 s | 29/04/2024 | Llamada en broma (secuela del meme) | "Yeah, hello, Desha." |
| [70.900](https://www.tiktok.com/@seanthompson864/video/7499499338553429278) | 3.117 | 77 | 160 | 190 | 4,9 | 169 s | 01/05/2025 | Sketch de cliente y crédito (**excluido**: crédito) | "What's going on, bro?" |
| [44.400](https://www.tiktok.com/@seanthompson864/video/7424964094479879455) | 1.902 | 37 | 12 | 81 | 2,1 | 36 s | 12/10/2024 | Sketch de serie (Hellcat) | "Ready? Yeah." |
| [25.800](https://www.tiktok.com/@seanthompson864/video/7489072356900506910) | 1.381 | 65 | 29 | 86 | 4,5 | 99 s | 03/04/2025 | Sketch | "Knocking on the door." |
| [15.400](https://www.tiktok.com/@seanthompson864/video/7486944012062969119) | 943 | 47 | 11 | 50 | 4,0 | 54 s | 28/03/2025 | Queja: "no me manden el informe de crédito por mensaje" (**excluido**: crédito) | "Look at me." |
| [7.255](https://www.tiktok.com/@seanthompson864/video/7505397750566014238) | 152 | 2 | 0 | 7 | 1,0 | 12 s | 17/05/2025 | Aviso con teléfono | Leyenda: "Call (678)… Sean the salesman i'm doing deals right here at Kia Calavan!!" |

**Doug Horner, [@benzsandbowties](https://www.tiktok.com/@benzsandbowties) (gerente general de ventas, Mercedes-Benz of North Olmsted)**

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|
| [451.100](https://www.tiktok.com/@benzsandbowties/video/7400952589828787487) | 34.600 | 1.287 | 1.185 | 3.786 | 11,0 | **530 s** | 09/08/2024 | Recorrido educativo por toda la gama, auto por auto, en el playón | "I'm gonna take you on a tour of the Mercedes Benz model family…" |
| [188.800](https://www.tiktok.com/@benzsandbowties/video/7507047210333343022) | 9.315 | 350 | 165 | 419 | 3,1 | 95 s | 21/05/2025 | "Estamos buscando vendedores" | "We're hiring." |
| [154.800](https://www.tiktok.com/@benzsandbowties/video/7511459431968738602) | 5.013 | 431 | 142 | 319 | 3,0 | 173 s | 02/06/2025 | Tasación de un usado tomado en parte de pago (**excluido**: usados) | "We just took in a very interesting trade…" |
| [134.600](https://www.tiktok.com/@benzsandbowties/video/7449525242990431530) | 5.688 | 575 | 156 | 351 | 3,8 | 89 s | 17/12/2024 | Pregunta a otros concesionarios (sistema para cotizar) | "If you're not a[n auto]motive dealer… I need your help." |
| [113.900](https://www.tiktok.com/@benzsandbowties/video/7423026497234980126) | 5.660 | 82 | 33 | 158 | 1,7 | 109 s | 07/10/2024 | Detrás de escena de una operación (cambiar un SL por una Clase G) | "He's looking to get a G550 to hopefully get a 63 sooner." |
| [113.200](https://www.tiktok.com/@benzsandbowties/video/7440506241782123807) | 5.698 | 271 | 62 | 165 | 2,0 | 193 s | 23/11/2024 | Explica a quién le vende una unidad escasa | "I wanna provide a little context to what I said in the video about the 4 by 4…" |
| [99.600](https://www.tiktok.com/@benzsandbowties/video/7397156572339899679) | 3.510 | 136 | 50 | 144 | 1,9 | 242 s | 29/07/2024 | Cliente que compara con una oferta sospechosa (**excluido**: precio) | "Tony, what's up?" |
| [77.400](https://www.tiktok.com/@benzsandbowties/video/7433480561898818847) | 3.884 | 146 | 125 | 96 | 2,9 | 159 s | 04/11/2024 | Llegaron unidades nuevas (bajan del camión) | "We had a truck drop off over the weekend with some really hot merch…" |
| [74.600](https://www.tiktok.com/@benzsandbowties/video/7432305943699852575) | 3.207 | 50 | 5 | 73 | 1,0 | 69 s | 01/11/2024 | Salir antes de un leasing (**excluido**: financiación) | "I have two sets of people here." |
| [25.200](https://www.tiktok.com/@benzsandbowties/video/7435712397513329950) | 945 | 74 | 30 | 23 | 2,1 | 124 s | 10/11/2024 | Llegaron unidades: "¿cuál te gusta?" | "We got a…" |

**Andrew Hiers, [@eldest_millennial](https://www.tiktok.com/@eldest_millennial) (Boniface Hiers Chrysler Dodge Jeep Ram).** Sus videos de autos son cantados y no tienen subtítulos automáticos, así que el gancho es la leyenda.

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho (leyenda) |
|---|---|---|---|---|---|---|---|---|---|
| [1.300.000](https://www.tiktok.com/@eldest_millennial/video/7610237217352600846) | 270.700 | 2.763 | **47.500** | 29.327 | **59,1** | 44 s | 24/02/2026 | Una unidad del stock (un Corvette **usado**) cantada como aria de ópera, con "preguntá por Andrew" | "TuranDON'T wait for the opportunity for this barely used Corvette Stingray 2LT to pass you by… Ask for Andrew the @Opera Car Guy!" |
| [59.100](https://www.tiktok.com/@eldest_millennial/video/7610850350341311758) | 7.191 | 127 | 1.051 | 595 | 27,9 | 48 s | 25/02/2026 | Respuesta a un comentario: le pidieron que le cante a una Nissan Rogue | "Replying to @Lynndiana.Jones We definitely take requests here 😂" |
| [15.800](https://www.tiktok.com/@eldest_millennial/video/7612882326703426830) | 1.779 | 18 | 141 | 163 | 19,2 | 45 s | 03/03/2026 | Secuela: el Corvette lo vendió otro vendedor (aria triste) | "For those who make it to the end, yes I do name all the cars on these videos…" |

**Charlie Foster, [@chas_1942](https://www.tiktok.com/@chas_1942) (John Sinclair Nissan)**

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|
| [1.300.000](https://www.tiktok.com/@chas_1942/video/7148834036129991982) | 22.000 | 2.016 | 714 | 361 | 0,8 | 9 s | 29/09/2022 (fuera de 2024–2026) | Sketch mudo de oficina | Leyenda: "Dealership Life…" |
| [69.700](https://www.tiktok.com/@chas_1942/video/7430215750641536299) | 983 | 86 | 62 | 96 | 2,3 | 39 s | 26/10/2024 | Sketch: cliente que lee un guion para negociar (**excluido**: precio) | "So are you going to be paying cash today?" |
| [52.000](https://www.tiktok.com/@chas_1942/video/7423909627789708574) | 1.194 | 65 | 84 | 73 | 3,0 | 29 s | 09/10/2024 | Sketch: "solo quiero el precio final" (**excluido**: precio) | "Well, what did you think about the car?" |

Otros tres de 2022–2023, con menos de 9.000 vistas cada uno: [1](https://www.tiktok.com/@chas_1942/video/7190782098624630059), [2](https://www.tiktok.com/@chas_1942/video/7245703133006171438), [3](https://www.tiktok.com/@chas_1942/video/7257624613537205550).

**BigMoosh, [@raffimoosh](https://www.tiktok.com/@raffimoosh) (concesionario no confirmado).** Hace de vendedor deshonesto en todos los sketches ("How can I screw you over today?").

| Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|
| [6.000.000](https://www.tiktok.com/@raffimoosh/video/7486543067315506475) | 604.800 | 2.448 | 25.300 | 66.949 | 15,4 | 91 s | 27/03/2025 | Sketch: cliente que llega preparado (número de stock, crédito preaprobado) (**excluido**: negociación) | "Hey, welcome in, sir." |
| [5.600.000](https://www.tiktok.com/@raffimoosh/video/7347450575652670766) | 155.800 | 3.076 | 14.300 | 27.229 | 7,4 | 71 s | 17/03/2024 | Sketch "táctica ilegal": seguros que supuestamente bajan la cuota (**excluido**: financiación) | "Don't fall for this at a dealership." |
| [1.700.000](https://www.tiktok.com/@raffimoosh/video/7376338734473645354) | 134.600 | 1.301 | 20.100 | 8.814 | 17,0 | 64 s | 03/06/2024 | Sketch: vendedor deshonesto y cliente sin crédito (**excluido**) | Frase con doble sentido sexual, después el sketch |
| [1.300.000](https://www.tiktok.com/@raffimoosh/video/7397458711071034667) | 207.800 | 303 | 1.159 | 12.063 | 10,2 | 64 s | 30/07/2024 | Sketch: cliente millonario mal vestido | Ídem |
| [883.200](https://www.tiktok.com/@raffimoosh/video/7394885728649399598) | 116.800 | 124 | 898 | 6.372 | 8,2 | 64 s | 23/07/2024 | Sketch: "los concesionarios odian la preaprobación" (**excluido**) | Ídem |
| [461.600](https://www.tiktok.com/@raffimoosh/video/7331817881551899946) | 35.300 | 167 | 231 | 1.617 | 4,0 | 81 s | 04/02/2024 | Sketch: clienta con mal crédito (**excluido**) | "Hey, excuse me." |
| [438.700](https://www.tiktok.com/@raffimoosh/video/7395247206451776811) | 66.100 | 61 | 278 | 3.851 | 9,4 | 66 s | 24/07/2024 | Sketch: cliente de 18 años | Doble sentido |
| [340.000](https://www.tiktok.com/@raffimoosh/video/7395988462765215019) | 54.300 | 91 | 1.065 | 4.237 | 15,6 | 63 s | 26/07/2024 | Sketch: padre e hijo | Doble sentido |
| [287.600](https://www.tiktok.com/@raffimoosh/video/7454644566935981358) | 39.100 | 70 | 744 | 1.797 | 8,8 | 67 s | 31/12/2024 | Sketch: 31 de diciembre | "Hey, bro, you trying to buy a car today?" |
| [241.300](https://www.tiktok.com/@raffimoosh/video/7330707583264656683) | 23.800 | 161 | 416 | 1.999 | 10,0 | 76 s | 01/02/2024 | Sketch: cliente que habla mal inglés (estereotipo) | "Excuse me." |
| [157.200](https://www.tiktok.com/@raffimoosh/video/7397089455317962030) | 20.700 | 41 | 206 | 1.222 | 9,1 | 62 s | 29/07/2024 | Sketch: vendedor que persigue al cliente desde que estaciona | "Hey, whoa, whoa." |

**Otros videos sueltos**

| Cuenta | Vistas | Me gusta | Coment. | Compart. | Guard. | C+G/1.000 | Dur. | Fecha | Formato | Gancho |
|---|---|---|---|---|---|---|---|---|---|---|
| @andrea.sells.cadillac (Andrews Cadillac) | [3.900.000](https://www.tiktok.com/@andrea.sells.cadillac/video/7509676335309147434) | 394.200 | 2.912 | 8.886 | 8.739 | 4,5 | 52 s | 29/05/2025 | Llamada recreada: un cliente pide hablar con "un vendedor" (hombre) y la pone a prueba | "Hello, is Andrew in sales?" |
| @marcarzz_ (Honda West) | [1.400.000](https://www.tiktok.com/@marcarzz_/video/7328433534396337450) | 74.500 | 985 | 1.057 | 1.804 | 2,0 | 9 s | 26/01/2024 | Baile en el salón (ex Jabbawockeez), "cambio de carrera" | Leyenda: "Never stop doing what you #love" |
| @chelseyinsales (concesionario no confirmado) | [62.600](https://www.tiktok.com/@chelseyinsales/video/7487662824840351018) | 4.274 | 55 | 67 | 178 | 3,9 | 100 s | 30/03/2025 | Un día de trabajo (el último sábado del mes) | "Yesterday was a busy one, so buckle up and come spend a day with me as a car saleswoman…" |

**Videos con números en prensa pero sin página medible**
- Joseph Rodriguez ([@jrodsellscars](https://www.tiktok.com/@jrodsellscars), concesionario no confirmado), 7 videos medidos de 14.400 a 120.900 vistas. El más visto es ["me arrepiento de haber vendido mi Scat Pack"](https://www.tiktok.com/@jrodsellscars/video/7445045023965531435) (120.900 vistas, 5,7 C+G/1.000). En otros cotiza un Hellcat usado con cuota mensual (**excluido**).
- La primera vez que Andrew publicó un Corvette fue el 21 de febrero, según el [Washington Post vía Spokesman-Review](https://www.spokesman.com/stories/2026/mar/06/his-opera-career-stalled-now-hes-a-car-salesman-an). Pero el número del video medido de 1,3 millones da 24/02/2026 (UTC). No sé si son dos videos distintos o si la nota cuenta la publicación en Instagram.

### Inferences
- **Lo que no se puede copiar:** los videos con más alcance de BigMoosh y de Charlie son de negociación, financiación y crédito, temas excluidos para Valparaiso. Los sketches de BigMoosh y algunos de Keshawn además abren con una frase de doble sentido sexual que no tiene nada que ver con el video, y BigMoosh hace siempre de vendedor tramposo. Las dos cosas chocan con el tono de un concesionario oficial y con la marca.
- **Lo que sí se puede copiar, por números:**
  - presentar una unidad real del stock con un talento propio (Andrew: 59,1 C+G/1.000);
  - una historia real de un cliente contada a cámara (Keshawn: 3,6 millones y 33.715 guardados);
  - una llamada recreada con conflicto (Andrea: 3,9 millones);
  - la pregunta al público sobre la marca (Sean: 2.642 comentarios con 134.300 vistas, unos 20 comentarios cada 1.000);
  - el recorrido largo por toda la gama (Doug: 451.100 vistas con casi 9 minutos y 11 C+G/1.000).

### Gaps
- No encontré URLs de videos de @hopedealswheels, @vincierge, @stephaniebristowxo, @isabelonthelot ni @jakesellskia. Sus perfiles están medidos, pero sus videos no.
- No hay datos de Instagram (pide sesión), donde estas cuentas también publican.
- Los videos de Andrew no tienen subtítulos automáticos (canta), así que no tengo la primera frase cantada.

## 3. ¿Qué formatos traen más alcance y cuáles más compartidos + guardados cada 1.000 vistas?

### Takeaway
Para alcance, los que más rinden son la **historia de un cliente**, la **llamada telefónica recreada** y el **humor del vendedor como persona** (meme, baile, listas de "qué dice tu auto de vos"), además de los temas excluidos (negociación y financiación). Para compartidos + guardados ganan por lejos **presentar una unidad con un talento propio** (ópera: 19 a 59 cada 1.000) y el **recorrido educativo largo** (11). Para comentarios, la **pregunta al público sobre la marca** (unos 20 cada 1.000). Las llegadas de unidades, los detrás de escena de una operación y los avisos con teléfono son lo que menos rinde.

### Cited Findings
**Videos de 2024–2026 medidos en esta nota, agrupados por formato** (cálculo propio con los números de la sección 2; las fuentes son los links de cada video).

| Formato | Videos | Vistas (mediana) | Vistas (máx.) | C+G/1.000 (total del grupo) | Comentarios/1.000 | Cuentas |
|---|---|---|---|---|---|---|
| Historia de un cliente, a cámara | 1 | 3.600.000 | 3.600.000 | 9,7 | 0,5 | @lifewithkey_ |
| Humor personal, no de autos (meme) | 1 | 2.100.000 | 2.100.000 | 34,4 | 0,6 | @seanthompson864 |
| Llamada telefónica (recreada o en broma) | 2 | 1.987.350 | 3.900.000 | 4,5 | 0,7 | @andrea.sells.cadillac, @seanthompson864 |
| Talento propio / tendencia (baile, 9 s) | 1 | 1.400.000 | 1.400.000 | 2,0 | 0,7 | @marcarzz_ |
| Lista de humor sobre autos ("qué dice tu auto de vos") | 2 | 1.170.050 | 1.500.000 | 5,0 | 2,7 | @lifewithkey_ |
| **Unidad del stock presentada con un talento propio** (ópera) | 2 | 657.900 | 1.300.000 | **58,6** | 2,1 | @eldest_millennial |
| **Recorrido educativo por la gama** (8:50 min) | 1 | 451.100 | 451.100 | **11,0** | 2,9 | @benzsandbowties |
| Sketch de salón (cliente y vendedor, sin plata de por medio) | 12 | 206.150 | 1.300.000 | 9,7 | 0,5 | @lifewithkey_, @raffimoosh, @seanthompson864 |
| Búsqueda de personal ("estamos contratando") | 1 | 188.800 | 188.800 | 3,1 | 1,9 | @benzsandbowties |
| **Pregunta al público sobre la marca** | 1 | 134.300 | 134.300 | 1,9 | **19,7** | @seanthompson864 |
| Detrás de escena del oficio (cómo cobra un vendedor, lujo vs. usados, pedir ayuda a colegas) | 3 | 127.900 | 134.600 | 3,8 | 2,1 | @benzsandbowties, @lifewithkey_ |
| Detrás de escena de una venta concreta | 2 | 113.550 | 113.900 | 1,8 | 1,6 | @benzsandbowties |
| Un día de trabajo | 1 | 62.600 | 62.600 | 3,9 | 0,9 | @chelseyinsales |
| Respuesta a un comentario (cantada) | 1 | 59.100 | 59.100 | 27,9 | 2,1 | @eldest_millennial |
| Llegada de unidades nuevas | 2 | 51.300 | 77.400 | 2,7 | 2,1 | @benzsandbowties |
| Aviso comercial con teléfono | 1 | 7.255 | 7.255 | 1,0 | 0,3 | @seanthompson864 |
| *Excluido: negociación de precio* | 4 | 129.700 | 6.000.000 | 14,9 | 0,4 | @raffimoosh, @lifewithkey_, @chas_1942 |
| *Excluido: financiación* | 3 | 883.200 | 5.600.000 | 7,5 | 0,5 | @raffimoosh, @benzsandbowties |
| *Excluido: crédito* | 4 | 266.250 | 1.700.000 | 13,9 | 0,7 | @raffimoosh, @seanthompson864 |
| *Excluido: usados / publicidad paga* | 3 | 154.800 | 1.500.000 | 3,3 | 1,6 | @lifewithkey_, @benzsandbowties |

**Formatos que existen pero que, por la regla del caso, no se recomiendan** (anotados para que se sepa que funcionan):
- negociación ("cómo conseguir el mejor precio", "solo quiero el precio final");
- crédito y cuota ("táctica ilegal", "cliente sin crédito", "¿te alcanza para un Hellcat?");
- tasación de usados;
- burla de un modelo de otra marca (Keshawn, 513.900 vistas, 2023).

**Cómo lo describen los propios vendedores:**
- Andrea Anderson: "funny skits and voicemail videos attract attention and generate millions of views", mientras que lo educativo sobre funciones y sobre el proceso de compra "establishes credibility". Usa videos de unidades recién llegadas para vender usados antes de que aparezcan en la web del concesionario ([CBT News, 19/11/2026](https://www.cbtnews.com/used-car-week-2026-andrea-anderson/)).
- Russ Richardson: su contenido va "from humorous skits to day-in-the-life videos". Lo que engancha es lo "relatable" más que el discurso de venta tradicional ([CBT News, 20/01/2025](https://www.cbtnews.com/how-russell-russ-flips-whips-richardson-went-from-detailing-to-dominating-social-media/)). En el podcast de Car Dealership Guy cuenta que saca las ideas de las situaciones de todos los días en el concesionario y que un sketch que casi no publica fue el que despegó ([CDG, 14/03/2024](https://www.dealershipguy.com/66-becoming-the-worlds-most-famous-car-salesman-getting-60m-monthly-views-on-tiktokig-how-much/)).
- Doug Horner muestra unidades recién llegadas, charlas con sus vendedores antes de cotizar, tasaciones y explicaciones sobre crédito ([CBT News, 16/01/2025](https://www.cbtnews.com/doug-benzandbowties-horners-guide-to-creating-an-authentic-and-effective-social-media-presence/)).
- Raul Tomsa usa videos de humor para llamar la atención y videos educativos para mostrar que sabe ([CBT News, 23/10/2026](https://www.cbtnews.com/raul-tomsa-brings-management-experience/)).
- Charlie Foster: un video sobre un cliente que no quería el nombre del concesionario en la cola de su auto pasó el millón de vistas y los 1.500 comentarios, casi todos de clientes contando lo que les pasó a ellos ([CBT News, 20/10/2022](https://www.cbtnews.com/auto-marketer-charlie-fosters-advice-to-salespeople-if-you-can-do-one-thing-today-go-make-a-tiktok/)).

### Inferences
- **El "talento propio aplicado a una unidad del stock" es el hallazgo más fuerte de la muestra.** Andrew le canta a un auto concreto, con su nombre y con "preguntá por Andrew". Sacó 47.500 compartidos con 1,3 millones de vistas. La gente se lo manda a otros porque es un espectáculo, no por el auto. La unidad era un Corvette usado, pero la estructura (una unidad real + una persona con algo único + su nombre como pedido) sirve igual para un 0 km.
- **Una pregunta concreta sobre la marca junta conversación barata.** Con "¿qué opinás de manejar un Kia?" más la garantía de la marca, Sean sacó 2.642 comentarios con 134.300 vistas: 20 cada 1.000, contra 0,5 de un sketch. Es la versión de concesionario oficial de la "pregunta de 12 segundos" de Bakersfield Hyundai que ya estaba en las notas anteriores.
- **El humor de vendedor llega lejos, pero lo que más alcanza es la persona, no el auto.** El meme de Sean (2,1 millones), el baile (1,4 millones) y las listas de Keshawn no venden nada en el video: hacen conocida a la cara. Coincide con lo que dijo el dueño y con la nota anterior: el producto solo saca poco.
- **Llegada de unidades, detrás de escena de una venta y avisos con teléfono rinden poco** incluso en una cuenta de 284.000 seguidores (Doug: 25.200 a 77.400 vistas y 1 a 2,9 C+G/1.000). Sirven para el que ya sigue la cuenta, no para crecer.
- **El recorrido largo (casi 9 minutos) por toda la gama funcionó** (451.100 vistas, 3.786 guardados) porque resuelve una confusión real ("una de las marcas más confusas"). Para Valparaiso, con varias marcas y modelos que el público no conoce (GWM, Haval, ORA, Tank, Changan, Deepal), el equivalente sería "te explico toda la gama en el salón". Es inferencia: es un solo video.

### Gaps
- Muchos formatos tienen 1 o 2 videos: las medianas por formato son orientativas, no estadística.
- No hay datos de cuántos mensajes o ventas trajo cada formato; solo testimonios generales (sección 4).

## 4. ¿Qué dicen (entrevistas, podcasts, prensa) sobre cómo el contenido se convierte en clientes, cuánto publican, cuánto tiempo les lleva, cómo cumplen con su concesionario y la marca, y qué evitan?

### Takeaway
Todos cuentan el mismo camino: la gente los ve durante meses, después **llama o escribe preguntando por esa persona** (por nombre), y viene incluso de otros estados. Andrea dice que los resultados aparecieron a los 3–6 meses y se volvieron constantes después de un año, con **1 a 2 horas por día** de trabajo. Los concesionarios los dejan **mientras no avergüencen al concesionario ni tergiversen a la marca**. Lo que evitan: hablar mal de la competencia, malas palabras y lo demasiado producido. Hay al menos un vendedor que cree que lo despidieron por un video sobre un modelo del salón.

### Cited Findings
**Cómo llegan los clientes**
- **Andrea Anderson (Andrews Cadillac):**
  - los clientes "call, message and send referrals every day"; le compraron desde Arizona, Florida, Texas, Wyoming y Montana ([CBT News, 14/10/2026](https://www.cbtnews.com/?p=253678));
  - vinieron compradores desde Illinois y Oregón, uno de ellos por un auto de USD 180.000 ([CBT News, 19/11/2026](https://www.cbtnews.com/used-car-week-2026-andrea-anderson/));
  - "Seeing a salesperson speak on video also removes the awkwardness of a first meeting" ([CBT News, 14/10/2026](https://www.cbtnews.com/?p=253678)).
- **Russ Richardson (Biondi Lincoln, enero de 2025):** sus ventas vienen sobre todo de referidos y de su presencia en redes, y los clientes lo reconocen en medio de la venta. "Every time I've ever asked somebody to buy a car on TikTok or whatever the platform, it has sold every single time" ([CBT News](https://www.cbtnews.com/how-russell-russ-flips-whips-richardson-went-from-detailing-to-dominating-social-media/)).
- **Jesse Cannon-Wallace (Mercedes-Benz of Atlanta Northeast):** "I find TikTok is actually bringing me new sales faster than any of the other platforms. I immediately noticed as my platform grew, I was getting more appointments" (a Digiday, citado por [CBT News](https://www.cbtnews.com/how-car-dealers-are-leveraging-tiktok-to-drive-sales-8-tips-for-success/)).
- **Raul Tomsa (Motor Werks):** un cliente lo encontró en TikTok y pidió turno para encargar un Porsche 911 nuevo. Un video con poca audiencia igual puede llegar a un comprador de la zona listo para comprar ([CBT News, 23/10/2026](https://www.cbtnews.com/raul-tomsa-brings-management-experience/)).
- **Andrew Hiers (Boniface Hiers CDJR):**
  - en su primer mes y algo vendió **un solo auto**;
  - consiguió un turno con un padre que quiere que su hijo le compre el primer auto a él porque alguien le pasó el video;
  - su gerente general dijo: "It just shows how powerful social media can be if you know how to use it".
  - ([Washington Post vía Spokesman-Review, 06/03/2026](https://www.spokesman.com/stories/2026/mar/06/his-opera-career-stalled-now-hes-a-car-salesman-an))
- **Jeremy Raaymaker (Mercedes-Benz Country Hills, Canadá):**
  - los gerentes recibieron llamadas de clientes que nombraban los videos ([CBT News, 22/07/2025](https://www.cbtnews.com/mercedes-benz-country-hill-specialist-jeremy-raaymaker-uses-humor-social-media-to-boost-sales/));
  - algunos clientes creían que los videos eran "purely a production" y tuvo que dejar claro que era un vendedor real que podía venderles el auto ([CBT News, 22/10/2026](https://www.cbtnews.com/jeremy-raaymaker-brings-baddie-in-a-benz/)).
- **Matt Hogan (Infiniti North Miami y Palm Beach Mitsubishi):**
  - un video crudo ayudando a aprobar el crédito de un cliente con mala historia desató una ola de mensajes privados;
  - hoy junta unos 1.000 contactos pagos y hasta 300 mensajes orgánicos por mes;
  - **entre el 60 y el 70 % de los vendedores que contrató en el último año llegaron por redes.**
  - ([CBT News, 17/08/2026](https://www.cbtnews.com/social-media-to-generate-1000-leads-a-month/))
- **Doug Horner:**
  - su contenido genera confianza y además le sirve para contratar ([CBT News, 16/01/2025](https://www.cbtnews.com/doug-benzandbowties-horners-guide-to-creating-an-authentic-and-effective-social-media-presence/));
  - según su propio podcast tiene "500K+ followers and 25MM+ viewers monthly" entre todas sus redes ([The Doug Horner Show, 24/03/2026](https://www.buzzsprout.com/2556081/episodes/18897878-he-went-from-sales-manager-to-car-salesman-the-vincierge));
  - según el podcast de Car Dealership Guy, la mitad de sus contactos viene de redes (resumen de búsqueda).
- **Cómo cierran el contacto en la propia cuenta (medido):**
  - Sean pone el teléfono en la leyenda y un formulario de Google en el link de la bio ([perfil](https://www.tiktok.com/@seanthompson864); [leyenda](https://www.tiktok.com/@seanthompson864/video/7428260849682271519));
  - Andrew canta "ask for Andrew" ([video](https://www.tiktok.com/@eldest_millennial/video/7610237217352600846));
  - Andrea y Doug ponen en la bio un link de contacto ("Work With Me", "Partnership Inquires") ([perfil de Andrea](https://www.tiktok.com/@andrea.sells.cadillac); [perfil de Doug](https://www.tiktok.com/@benzsandbowties)).
- **Antecedente anterior a 2024:** Tianna Mick, entonces vendedora de salón, contó que pasó de 0 a 25.000 seguidores y que con un solo video viral (2,5 millones de vistas) vendió 10 autos en su primer mes con TikTok. Es testimonio propio ([Digital Dealer, ene./feb. 2023](https://read.nxtbook.com/digital_dealer/dealer_magazine/jan_feb_2023/how_your_team_can_sell_cars_w.html)).

**Frecuencia y tiempo**
- **Andrea:**
  - dedica "one to two hours of her day shooting, editing and posting";
  - vio resultados a los 3–6 meses y un canal de ventas constante después de un año de publicar seguido;
  - publica lo mismo en TikTok, Instagram, Facebook, YouTube y LinkedIn porque "different age groups use different apps".
  - ([CBT News, 14/10/2026](https://www.cbtnews.com/?p=253678))
  - Empezó a armar su presencia digital un año y medio antes de la entrevista y le adjudica a la capacitación de Russ Richardson el haber armado una estrategia repetible ([CBT News, 19/11/2026](https://www.cbtnews.com/used-car-week-2026-andrea-anderson/)). (La nota escribe "Russ Phillips", pero lo presenta como "Russ Flips Whips".)
- **Raul Tomsa:** se comprometió a publicar **100 días seguidos** y terminó con unos 5.000 seguidores ([CBT News](https://www.cbtnews.com/raul-tomsa-brings-management-experience/)). Hoy tiene 9.939 ([perfil](https://www.tiktok.com/@vincierge)).
- **Russ** (marzo de 2024): 700.000 seguidores y 60 millones de vistas por mes trabajando de vendedor a tiempo completo; en el episodio habla de cuánto gana vendiendo y cuánto con el contenido ([CDG](https://www.dealershipguy.com/66-becoming-the-worlds-most-famous-car-salesman-getting-60m-monthly-views-on-tiktokig-how-much/)). Hoy su bio dice que capacita a vendedores ([perfil](https://www.tiktok.com/@russflipswhips)).
- **Cantidad de videos publicados (perfiles medidos):**

  | Cuenta | Videos |
  |---|---|
  | Keshawn | 2.942 |
  | Jesse | 2.997 |
  | Russ | 2.009 |
  | Doug | 1.765 |
  | Charlie | 1.349 |
  | BigMoosh | 815 |
  | Andrea | 461 |
  | Andrew | 347 |
  | Sean | 330 |

**Cumplimiento con el concesionario y la marca**
- **Raul Tomsa:** el dueño de Motor Werks lo apoya con la condición de que su contenido "doesn't embarrass the dealership or misrepresent the company or the brands he represents" ([CBT News](https://www.cbtnews.com/raul-tomsa-brings-management-experience/)).
- **Russ:** algunos directivos tenían reservas por sus videos "edgy"; los convenció con equilibrio y "loyalty to the brand" ([CBT News](https://www.cbtnews.com/how-russell-russ-flips-whips-richardson-went-from-detailing-to-dominating-social-media/)).
- **Charlie Foster:** todo su contenido es "clean", sin malas palabras: "A child could watch this video just as much as an adult". Contesta todos los comentarios, también los negativos, porque trata a cada seguidor como un futuro cliente ([CBT News, 2022](https://www.cbtnews.com/auto-marketer-charlie-fosters-advice-to-salespeople-if-you-can-do-one-thing-today-go-make-a-tiktok/)).
- **Mercedes-Benz Country Hills:** en algunos videos el guion y la producción eran de una gerente de marketing y de una redactora de contenido, y otros vendedores sumaron los suyos ([CBT News, 2025](https://www.cbtnews.com/mercedes-benz-country-hill-specialist-jeremy-raaymaker-uses-humor-social-media-to-boost-sales/)).
- **Matt Hogan** no obliga al personal a salir en cámara: da el ejemplo él ([CBT News](https://www.cbtnews.com/social-media-to-generate-1000-leads-a-month/)).
- **Casos de despido (riesgo):**
  - Ali (@keys.approvals) cree que lo echaron por un video de 35 segundos, con 10,8 millones de vistas, que decía que nadie quiere un modelo del salón (un Nissan Leaf). El gerente le dijo "performance" ([Daily Dot, 09/10/2025](https://www.dailydot.com/news/nissan-leaf-least-sellable-car/)).
  - Un vendedor de Wisconsin fue despedido después de un video "en broma" en el que decía haberle cobrado de más a una madre soltera (resumen de búsqueda, [The Autopian](https://www.theautopian.com/this-salesman-said-his-tiktok-about-overcharging-a-single-mom-was-a-joke-the-dealership-still-fired-him/)).

**Qué evitan o recomiendan**
- **Matt Hogan:** "Avoid hating on competitors: Criticizing rival stores or feeding negative 'car salesman' stereotypes alienates customers". Su consejo para arrancar: un video de dos minutos celebrando una entrega y etiquetando al comprador, que así llega a toda su red ([CBT News](https://www.cbtnews.com/social-media-to-generate-1000-leads-a-month/)).
- **Doug Horner:**
  - empezar a filmar sin obsesionarse;
  - evitar lo "perfectly polished", porque lo muy editado "can come across as commercialized";
  - empezar con una sola plataforma (TikTok o Instagram).
  - ([CBT News](https://www.cbtnews.com/doug-benzandbowties-horners-guide-to-creating-an-authentic-and-effective-social-media-presence/))
- **Andrea:** la gente responde más a personas reales que a promos de la empresa, y un error o una pausa te hace más humano. Para el que le cuesta la cámara: contestar en video las preguntas que los clientes hacen todos los días ([CBT News](https://www.cbtnews.com/?p=253678)). Explica cómo funciona una operación y qué cargos se pueden negociar ([CBT News](https://www.cbtnews.com/used-car-week-2026-andrea-anderson/)).
- **Jeremy Raaymaker:** que el contenido sea "an authentic extension of their personalities rather than inventing a gimmick" ([CBT News, 2026](https://www.cbtnews.com/jeremy-raaymaker-brings-baddie-in-a-benz/)). A los concesionarios que dudan: "Put your ego to the side and have some fun with it" ([CBT News, 2025](https://www.cbtnews.com/mercedes-benz-country-hill-specialist-jeremy-raaymaker-uses-humor-social-media-to-boost-sales/)).
- **Raul Tomsa:** no desanimarse si un video no se viraliza ([CBT News](https://www.cbtnews.com/raul-tomsa-brings-management-experience/)).

### Inferences
- **El contacto va dirigido a la persona, no a la empresa** ("preguntá por Andrew", "llamá a Sean", "vinieron a comprarle a ella"). Para Valparaiso, cada cara necesita su propio canal de contacto (WhatsApp o formulario con su nombre) y el concesionario tiene que registrar de qué video vino cada consulta, si no no se puede medir.
- **El plazo realista** es 3–6 meses de publicar seguido para ver consultas y alrededor de un año para un flujo constante (Andrea), con 1–2 horas por día. Andrew muestra que un video de 1,3 millones no se traduce en ventas inmediatas (1 auto en su primer mes y algo).
- **Por cumplimiento conviene escribir reglas antes de empezar:**
  - no hablar mal de ningún modelo del salón ni de otras marcas;
  - no hacer de vendedor tramposo, aunque sea en broma;
  - nada de malas palabras ni de doble sentido;
  - no prometer precios ni financiación fuera de lo aprobado.
- **El canal también sirve para contratar** (Hogan, Doug). Es un beneficio extra para el concesionario y un dato para convencer a la gerencia.

### Gaps
- Todas las cifras de ventas o consultas son testimonio propio: ninguna fuente muestra datos de CRM.
- No encontré reglas escritas de una marca automotriz sobre el contenido personal de los vendedores de su red. Solo hay condiciones del concesionario (Motor Werks) contadas en prensa.
- No escuché los podcasts completos (CDG #66, The Doug Horner Show, Inside Automotive de abril de 2026): solo leí sus resúmenes.

## 5. ¿Qué tienen en común los mejores videos en los primeros 2 segundos, en la duración y en el final?

### Takeaway
Los que más rinden **arrancan en medio de la acción, con la persona ya hablando o cantando en el cuadro 0**: sin presentación, sin logo, sin "hola, soy…". La primera frase plantea un conflicto o una promesa. La mayoría dura **entre 30 y 95 segundos**: solo el baile y el sketch mudo duran 9 s, y el recorrido de la gama, casi 9 minutos. Terminan **en el remate o en un pedido dicho por la propia persona** ("preguntá por Andrew", "comentá qué auto manejás"), sin placa final. El teléfono va en la leyenda, no en el video.

### Cited Findings
**Primeros 2 segundos (primera frase de los subtítulos de cada video medido):**
- **Conflicto inmediato:** "Hello, is Andrew in sales?". El cliente no cree que una mujer venda autos ([Andrea, 3,9 millones](https://www.tiktok.com/@andrea.sells.cadillac/video/7509676335309147434)).
- **Afirmación personal que abre una historia:** "I know I said this a lot, but you guys I love it here. These customers want me to make money." ([Keshawn, 3,6 millones](https://www.tiktok.com/@lifewithkey_/video/7322930491819035906)).
- **Promesa sobre el que mira:** "This is what the car you drive says about you" ([Keshawn, 1,5 millones](https://www.tiktok.com/@lifewithkey_/video/7668362483450645767)) y "Here's how car salesmen get paid at the dealership" ([Keshawn](https://www.tiktok.com/@lifewithkey_/video/7508079409493019912)).
- **Advertencia:** "Don't fall for this at a dealership." ([BigMoosh, 5,6 millones](https://www.tiktok.com/@raffimoosh/video/7347450575652670766); tema excluido).
- **Arranque en medio del sketch:**
  - "Hey, man, I know that's him right there." ([Sean, 2,1 millones](https://www.tiktok.com/@seanthompson864/video/7343649053143534891));
  - "I'm a car salesman." ([Sean, 713.400](https://www.tiktok.com/@seanthompson864/video/7328419712277204267));
  - "Hey, welcome in, sir." ([BigMoosh, 6 millones](https://www.tiktok.com/@raffimoosh/video/7486543067315506475)).
- **Talento desde el cuadro 0:**
  - Andrew canta frente al auto con su credencial de vendedor ([Washington Post vía Spokesman-Review](https://www.spokesman.com/stories/2026/mar/06/his-opera-career-stalled-now-hes-a-car-salesman-an); [video, 1,3 millones](https://www.tiktok.com/@eldest_millennial/video/7610237217352600846));
  - el vendedor de Honda West baila en el salón ([1,4 millones](https://www.tiktok.com/@marcarzz_/video/7328433534396337450)).
- **Doble sentido sexual sin relación con el video:** varios sketches de BigMoosh ("So then she turned around and…", [1,7 millones](https://www.tiktok.com/@raffimoosh/video/7376338734473645354)) y dos de Keshawn ("Note to self, I like it when she goes slow", [81.800](https://www.tiktok.com/@lifewithkey_/video/7410188913412705543)) abren así y recién después empieza el sketch.
- **Anuncio de propósito para un video largo:** "I'm gonna take you on a tour of the Mercedes Benz model family I realize that this is one of the more confusing brands…" ([Doug, 451.100 vistas con 530 s](https://www.tiktok.com/@benzsandbowties/video/7400952589828787487)).

**Duración (videos medidos de 100.000 vistas o más):**

| Duración | Videos | Ejemplos |
|---|---|---|
| 29–35 s | 3 | Keshawn y Edmunds, 29 s; Sean, 32 y 35 s |
| 44–95 s | 18 | Entre ellos los de 3,9, 3,6, 6,0 y 5,6 millones |
| 9 s | 2 | El baile y el sketch mudo de Charlie, de 2022 |
| 98–193 s | 6 | La pregunta de Sean (98 s), el sketch de Sean (141 s) y cuatro de Doug (95–193 s) |
| 530 s | 1 | El recorrido de Doug |

(Duraciones de las tablas de la sección 2.)

**Final (últimas frases de los subtítulos):**
- **Remate del sketch, sin cartel:**
  - "See you tomorrow at two." ([Andrea](https://www.tiktok.com/@andrea.sells.cadillac/video/7509676335309147434));
  - "Okay, now throw on some floor mats. I'll sign right now." ([BigMoosh](https://www.tiktok.com/@raffimoosh/video/7486543067315506475));
  - "…everybody won in this situation." ([Keshawn](https://www.tiktok.com/@lifewithkey_/video/7322930491819035906)).
- **Pedido de comentario o de etiqueta, dicho por la persona:**
  - "Comment down below what car you drive to see what it means about you." ([Keshawn](https://www.tiktok.com/@lifewithkey_/video/7632074115951693064));
  - "tag a friend that might relate to this" ([Keshawn](https://www.tiktok.com/@lifewithkey_/video/7668362483450645767));
  - "Let me know what you're looking for if you are Kia fan… Drop your comments below." ([Sean](https://www.tiktok.com/@seanthompson864/video/7511443626065431839)).
- **Firma con nombre:** "my name is Doug from Benz and Bowties, have a great night" ([Doug](https://www.tiktok.com/@benzsandbowties/video/7400952589828787487)). En el video de Andrew, el pedido va cantado en la letra ("Ask for Andrew") y escrito en la leyenda ([video](https://www.tiktok.com/@eldest_millennial/video/7610237217352600846); [Washington Post vía Spokesman-Review](https://www.spokesman.com/stories/2026/mar/06/his-opera-career-stalled-now-hes-a-car-salesman-an)).
- **Serie y secuela:** Andrew hizo la segunda parte del Corvette cuando lo vendió otro, y otra a pedido de un comentario. Sean repite personajes (Officer Earl, "Hellcat Hell Naww"). ([Andrew 1](https://www.tiktok.com/@eldest_millennial/video/7612882326703426830), [Andrew 2](https://www.tiktok.com/@eldest_millennial/video/7610850350341311758), [Sean](https://www.tiktok.com/@seanthompson864/video/7363298897059499306))
- **El aviso solo funciona mal:** el video de Sean que es solo el aviso con teléfono (12 s) sacó 7.255 vistas, contra 134.300 a 2,1 millones de sus videos con historia ([aviso](https://www.tiktok.com/@seanthompson864/video/7505397750566014238)).

### Inferences
- **Patrón que se puede copiar para los vendedores de Valparaiso:**
  - cuadro 0 con la persona ya en acción en el salón o el playón;
  - primera frase con un conflicto real del oficio ("¿me pasás con un vendedor?") o una promesa sobre el que mira ("lo que dice tu auto de vos");
  - entre 30 y 90 segundos;
  - final en el remate o en un pedido dicho por la persona con su nombre ("preguntá por [nombre]");
  - el teléfono o el WhatsApp en la leyenda y en el comentario fijado, no en una placa.
- **Las series y las secuelas** (el auto que vendió otro, el pedido de un comentario) multiplican los videos con la misma cara y el mismo auto. Encaja con la regla de la cuenta de "una promesa que se paga al final".
- **No copiar el doble sentido sexual del arranque ni el personaje del vendedor tramposo**, aunque den alcance: van contra el tono que pidió el dueño ("profesional de concesionario") y contra lo que recomiendan Hogan y Raul (no alimentar el estereotipo, no avergonzar al concesionario).

### Gaps
- Mido la primera frase hablada, no lo que se ve en el cuadro 0. No descargué los videos para ver el primer cuadro ni el texto en pantalla, salvo en un caso que traía el texto en sus subtítulos.
- No hay datos de retención por segundo de estos videos: TikTok no los publica en la página. Lo de los primeros 2 segundos sale de la frase de apertura, no de una curva.
