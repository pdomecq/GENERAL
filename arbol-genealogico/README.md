# Árbol genealógico de Pedro Domecq Vergara

Ascendencia hasta el último antepasado documentado en fuentes públicas en línea
(compilado el 28-IX-2026). La versión visual e interactiva está en [`arbol.html`](arbol.html).

Numeración **Sosa-Stradonitz**: tú eres el nº 1; el padre de *n* es *2n* y la madre *2n+1*.
Fechas al estilo de los registros parroquiales (día-mes en romanos-año). "N." = nombre de pila no localizado; "h." = hacia.

Grado de certeza: **[C]** confirmado en fuentes de referencia (Wikipedia, Real Academia de la Historia, estudios académicos) o por ti ·
**[Á]** solo en árboles publicados (Geneanet, Geni, FamilySearch) · **[D]** deducido · **[?]** sin documentar.

## El libro de familia: «De dónde venimos»

En [`libro/`](libro/) está el libro, escrito en nombre de los hermanos Domecq Vergara, maquetado para encuadernar en tapa dura a **168 × 240 mm** (132 páginas):

- [`De-donde-venimos-imprenta.pdf`](libro/De-donde-venimos-imprenta.pdf): el interior para la imprenta, a 174 × 246 mm (3 mm de sangrado por lado, con la caja de corte marcada), páginas sueltas y consecutivas, total múltiplo de 4, capítulos en página impar.
- [`De-donde-venimos-cubierta-stamping.pdf`](libro/De-donde-venimos-cubierta-stamping.pdf): la cubierta para grabar en oro sobre símil piel (contraportada + lomo + portada y 20 mm por lado para forrar el cartón). Lo negro es lo que se graba.
- [`De-donde-venimos-cubierta-maqueta.pdf`](libro/De-donde-venimos-cubierta-maqueta.pdf): cómo queda la cubierta, en verde y oro.
- [`De-donde-venimos-cubierta-impresa.pdf`](libro/De-donde-venimos-cubierta-impresa.pdf): la otra opción, la cubierta impresa a todo color para tapa dura de cartoné, con las armas en color y un texto en la contraportada.
- [`De-donde-venimos.pdf`](libro/De-donde-venimos.pdf): el mismo libro recortado, para leer en pantalla, y su versión web, [`libro.html`](libro/libro.html).

- **Contenido:** diez capítulos (quiénes somos, la línea más antigua, las nueve ramas con su árbol y sus fichas, títulos, órdenes y cuatro costados, personajes, apellidos y escudos, cronología, el árbol completo y lo que queda por investigar), las fuentes y unas páginas para completar a mano.
- **Ilustraciones:** las armas de los cuatro costados en la portada, los escudos de Domecq, Bohórquez, Vergara, López de Carrizosa, Villavicencio, Figueroa y Spínola, las cruces de las órdenes y las coronas de los títulos junto a cada antepasado, dos mapas (orígenes de las familias y la tierra de Cádiz y Sevilla), la ilustración del valle del Roncal y unas treinta imágenes de Wikimedia Commons: retratos de familia (Pedro Domecq Lembeye, Pedro Domecq Loustau y Carmen Núñez de Villavicencio, González Ángel, Thebussem, Olaguer Feliú, Meléndez Bruna, Molina, Ahumada, Bruna, Gómez-Imaz, Cañal), la *Adoración de los Reyes Magos* de Velázquez, los reyes que dieron los títulos, Alfonso X, un grabado de la bodega de González y Byass (1865), el mapa de la Audiencia de Quito (1779) y vistas de Usquain, Orthez, Navarrenx, Urzainqui, Ubrique y Jerez. Los autores y licencias van en el capítulo de fuentes.

Los datos salen de `arbol.html`, así que el libro se rehace con lo último del árbol:

```
cd libro && python3 generar_libro.py     # necesita node, python3 con pymupdf y Chromium
cd libro && python3 cubierta.py          # la cubierta; con --lomo MM si la imprenta da otra medida
```

Los escudos se dibujan en `libro/heraldica.py` con figuras del Fantasy Map Generator (CC0 y WappenWiki, CC BY-NC-SA 3.0).
Los mapas ya están en `libro/ilustraciones/`; para rehacerlos: `cd libro/mapas && npm install es-atlas world-atlas topojson-client d3-geo && node hacer_mapas.js`.
Las fotos están en `libro/ilustraciones/fotos/`. `libro/fotos.py` es su catálogo (archivo de Commons, recorte, autor y licencia) y `libro/preparar_fotos.py CARPETA` las recorta y reduce a partir de las descargas.

### Encargarlo encuadernado

Pensado para [La Imprenta CG](https://imprentaonline.laimprentacg.com/es/producto/114-imprimir-tesis-tapa-dura-stamping) (Valencia), producto «Tesis clásica stamping»: tapa dura de cartón de 2,5 mm forrada en símil piel (guáflex) con el título y las armas grabados en oro, desde 2 ejemplares, envío a toda España. Opciones para el pedido:

| Opción | Elegir |
|---|---|
| Tamaño | 168 × 240 |
| Páginas | 132 en color y 0 en blanco y negro, impresión a dos caras |
| Papel | estucado mate, 150 g (o 130 g, más ligero) |
| Guardas | offset ahuesado |
| Símil piel | verde (también hay marrón, negro, rojo y azul oscuro) |
| Stamping | oro, en portada; en «observaciones», pedir que graben también el lomo con el mismo archivo |
| Muestra previa | recomendable (un ejemplar de prueba en tapa blanda; añade 6 días laborables) |
| Cantidad | 7 |

Se suben el interior (`De-donde-venimos-imprenta.pdf`) y la cubierta (`De-donde-venimos-cubierta-stamping.pdf`). El lomo está calculado en unos 14 mm; si la imprenta da otra medida, se rehace la cubierta con `python3 cubierta.py --lomo MM`. Plazo: 10 a 15 días laborables, más unos 10 por el grabado en oro.

Otra opción, también en La Imprenta CG: [«Libros color tapa dura»](https://imprentaonline.laimprentacg.com/es/producto/3-imprimir-libros-color-tapa-dura) (cartoné con la cubierta impresa a todo color y cosido con hilo), en el mismo tamaño 168 × 240, papel estucado mate de 150 g y peliculado mate o tacto seda. Se suben el mismo interior y `De-donde-venimos-cubierta-impresa.pdf`, que lleva 20 mm de más por cada lado para forrar el cartón; si la imprenta pide otra medida de lomo o de sangrado, se rehace con `python3 cubierta.py --lomo MM`.

### Con prisa: en A4 y en pocos días

`python3 version_a4.py` amplía el libro a A4 sin rehacerlo (`De-donde-venimos-A4.pdf`) y prepara la portada en color (`De-donde-venimos-portada-A4.pdf`) y el arte del grabado en oro de portada y lomo (`De-donde-venimos-grabado-portada.pdf` y `-lomo.pdf`) con las medidas y la letra de las plantillas de [BachelorPrint](https://www.bachelorprint.com/es/imprimir-online/encuadernacion/encuadernacion-tapa-dura/), que encuaderna en tapa dura verde y anuncia entrega exprés. Hay que ejecutarlo después de `generar_libro.py` y `cubierta.py`.

## Tu línea más antigua: 25 generaciones, de 1264 a hoy

Va por tu padre, los Domecq, tu trastatarabuela Carmen Núñez de Villavicencio y los marqueses de Valhermoso.
El documento directo más antiguo es el mayorazgo de Pedro Camacho de Villavicencio «el Rico» (1507); la historiografía
del linaje lo remonta hasta Miguel Fernández de Villavicencio, caballero de la conquista de Jerez (1264).
Como entra por los tatarabuelos Domecq–Rivero, que están dos veces en tu árbol, toda esta línea es antepasada
tuya por las dos vías, la de tu padre y la de tu madre.

| Gen. | Nº Sosa | Antepasado | Datos | Certeza |
|---|---|---|---|---|
| XXV | 17.367.424 | Miguel Fernández de Villavicencio | Caballero de la conquista de Jerez (1264); tronco de los Villavicencio jerezanos | [D] |
| XXIV | 8.683.712 | Gonzalo Núñez de Villavicencio × María Alonso de Astudillo | h. 1280–1340; regidor de Jerez; batalla del Salado (1340) | [D] |
| XXIII | 4.341.856 | Lorenzo Fernández de Villavicencio | h. 1300–h. 1370; alcaide del alcázar de Jerez desde 1326 (biografía en la RAH) | [D] |
| XXII | 2.170.928 | Nuño Fernández de Villavicencio | Leal a Pedro I; murió en Granada | [D] |
| XXI | 1.085.464 | Lorenzo Fernández de Villavicencio | Alcaide del alcázar el 13-VI-1406 (o su hermano Nuño: enlace sin confirmar) | [D] |
| XX | 542.732 | Alonso Núñez de Villavicencio × Antonia Ximénez Camacho | Mediados s. XV; alcalde mayor de Jerez | [Á] |
| XIX | 271.366 | Pedro Camacho de Villavicencio «el Rico» × Teresa de Zuazo | Veinticuatro; mayorazgo de 1507, el más antiguo conservado de Jerez | [C] |
| XVIII | 135.683 | Catalina Núñez de Villavicencio Camacho × Luis de Spínola y Contreras | Él, servidor de los Reyes Católicos, conquista de Granada; hijo del comendador genovés Agustín Spínola | [Á] |
| XVII | 67.841 | Mencía Spínola († 1543) × Juan Fernández de Villavicencio y Carrizosa | Señor de Valhermoso; sirvió a Carlos V; mayorazgo 2-III-1543 | [Á] |
| XVI | 33.920 | Agustín Fernández de Villavicencio y Spínola × Mencía de Valdespino | Señor de Valhermoso y Pozuela | [Á] |
| XV | 16.960 | Lorenzo de Villavicencio y Zuazo × Clara Núñez de Villavicencio y Dávila | Caballero de Santiago; regidor perpetuo de Cádiz | [Á] |
| XIV | 8.480 | Lorenzo Fernández de Villavicencio y Núñez de Villavicencio | Señor de Valhermoso y Pozuela; doc. 1588 | [Á] |
| XIII | 4.240 | Lorenzo Fernández de Villavicencio × Ana María Benítez Melgarejo y Dávila | Señor de Valhermoso y Pozuela | [C] |
| XII | 2.120 | Lorenzo Fernández de Villavicencio y Benítez Melgarejo × Catalina de Villavicencio y Zacarías | I marqués de Valhermoso de Pozuela (1681); † Madrid 30-XI-1707 | [C] |
| XI | 1.060 | Lorenzo Fernández de Villavicencio y Villavicencio × María Manuela Spínola y Villaviciosa | II marqués (1665–1741); comandante general de Canarias | [C] |
| X | 530 | Lorenzo Antonio Fernández de Villavicencio y Spínola × María Josefa Paula de Villavicencio | III marqués (1712–1773) | [Á] |
| IX | 265 | Petronila Inés Fernández de Villavicencio × José Antonio Núñez de Villavicencio y Zurita | Casaron el 6-XI-1754 | [Á] |
| VIII | 132 | José Núñez de Villavicencio y Fernández de Villavicencio × Inés de Angulo y Lasso de la Vega | Bautizado en Jerez el 19-II-1758; conde de Cañete del Pinar | [Á] |
| VII | 66 | José Juan Núñez de Villavicencio y Angulo × María Regla Olaguer-Feliú | 1800–1875; casaron en San Miguel de Jerez el 15-I-1834 | [C] |
| VI | 33 | Carmen Núñez de Villavicencio y Olaguer-Feliú × Pedro Domecq Loustau | 1840–1923; I marquesa de Domecq d'Usquain | [C] |
| V | 16 | Pedro Domecq Núñez de Villavicencio × María Rivero González | I marqués de Casa Domecq | [C] |
| IV | 8 | José Manuel Domecq Rivero × María del Carmen Hidalgo Enrile | 1895–1981 | [C] |
| III | 4 | José Manuel Domecq Hidalgo × Victoria Bohórquez Mora-Figueroa | | [C] |
| II | 2 | Pablo Domecq Bohórquez × Beatriz Vergara Domecq | | [C] |
| I | 1 | Pedro Domecq Vergara | | |

### Otras ramas que llegan lejos
- **Spínola (Génova), s. XV:** Agustín Spínola (nº 271.364), comendador al servicio del marqués de Villena.
- **Domecq (Béarn), 1364:** el 5-IV-1364 Bertrand, señor de la casa Domecq de Usquain, rindió homenaje a Gaston Fébus en Orthez; la casa figura en el censo del Béarn de 1385; un Juan de Domecq rindió homenaje a Luis XIV el 18-III-1666. Jean Domecq (h. 1759–1831, nº 128) casó el 25-VII-1780 con Catherine Lembeye Haurie (nº 129), sobrina de Juan Haurie, el comerciante de vinos de Jerez.
- **Zurita (marqueses de Campo Real), s. XVII:** Álvaro Diego de Zurita y Haro (nº 1.058).
- **Lasso de la Vega (Écija), 1679:** García Lasso de la Vega y Valbuena (nº 1.068).
- **Olaguer-Feliú, 1716:** Tomás Olaguer Feliú × María Josefa Heredia (Jaca, 1716) (nº 268–269), padres del virrey del Río de la Plata Antonio Olaguer Feliú y de tu antepasado José (bautizado en Barcelona en 1747).
- **Pardo de Figueroa, s. XVIII:** Francisco Manuel Pardo de Figueroa y Legobien (nº 296), bisabuelo del «Doctor Thebussem».
- **Vergara (valle del Roncal), 1726:** Francisco Vergara Lorea (nº 192, enlace deducido), nacido en Urzainqui, con bodegas en El Puerto de Santa María desde 1765. Sus nietos, los Vergara y Vegas, llevaron la casa a Jerez en 1869. Historia contada en *La familia Vergara del Norte al Sur*, de Alfonso de la Calle Vergara.
- **Lacave (Béarn), 1776:** Pedro Lacave Miramont, nacido en Navarrenx, fundó Lacave y Cía. en Cádiz en 1810; su sobrino Pedro Lacave Soulé (nº 104) es tu antepasado.
- **Carrizosa (conquista de Jerez), 1266:** el linaje arranca de Rodrigo de Carrizosa, que recibió tierras en el repartimiento de Jerez en 1266. Íñigo López de Carrizosa (n. 1440, nº 271.362), veinticuatro, fundó en 1479 la capilla funeraria de la familia en San Juan de los Caballeros; su hija Isabel Melgarejo y Carrizosa casó con Diego Fernández de Villavicencio, señor de Valhermoso (nº 135.680–135.681). Por tu bisabuela Ángeles desciendes además de los López de Carrizosa por línea de varón, hasta el veinticuatro Álvaro López de Carrizosa Perea († 1770, nº 480).
- **Mora-Figueroa (Tamarón), 1711:** Ignacio Teodomiro Mora-Figueroa y Gutiérrez del Mazo (nº 704), caballero de Calatrava en 1711 y II marqués de Tamarón.

## Lo más llamativo de las ramas recientes: dos veces Domecq

Tus bisabuelos José Manuel Domecq Rivero (nº 8, vía paterna) y Juan Pedro Domecq Rivero (nº 14, vía materna)
eran hermanos, hijos del I marqués de Casa Domecq. Tu abuelo José Manuel Domecq Hidalgo y tu abuela
Beatriz Domecq López de Carrizosa eran primos hermanos, y tus padres son primos segundos.
Por eso Pedro Domecq Núñez de Villavicencio × María Rivero González ocupan dos casillas: nº 16–17 y nº 28–29.

## Los más ilustres y los más curiosos

Antepasados directos, con su número, y parientes cercanos, con la persona de tu árbol por la que te llegan.

- **Miguel Fernández de Villavicencio (nº 17.367.424), 1264.** Caballero de la conquista de Jerez con Alfonso X y tronco de los Villavicencio jerezanos. Es tu antepasado más antiguo, aunque su enlace con los siguientes es deducido.
- **Lorenzo Fernández de Villavicencio (nº 4.341.856), 1326.** Alfonso XI lo nombró alcaide del alcázar de Jerez y lo hizo caballero de la Banda; Pedro I premió su lealtad. Tiene biografía en la Real Academia de la Historia.
- **Pedro Camacho de Villavicencio «el Rico» (nº 271.366), 1507.** El caballero jerezano más rico de su tiempo. Su mayorazgo es el más antiguo que se conserva en Jerez y el primero regido por las Leyes de Toro.
- **Luis de Spínola y Contreras (nº 135.682).** Hijo de un comendador genovés, luchó en la conquista de Granada con los Reyes Católicos.
- **Juan Fernández de Villavicencio y Carrizosa (nº 67.840).** Sirvió a Carlos V en la guerra de las Comunidades.
- **Lorenzo Fernández de Villavicencio y Benítez Melgarejo (nº 2.120), I marqués de Valhermoso (1681).** Caballero de Calatrava, corregidor de Toledo y de Madrid, asistente de Sevilla y mayordomo mayor de la reina Mariana de Austria. Su hijo gobernó Canarias de 1723 a 1735.
- **Antonio Olaguer Feliú, hermano de tu 6.º abuelo José (nº 134).** Virrey del Río de la Plata (1797–1799) y secretario de Guerra de Carlos IV.
- **Juan Haurie, hermano de tu 7.ª abuela Marie (nº 259).** Nacido en Vielleségure (Béarn) en 1719, llegó a Jerez como refugiado en 1740. En 1764 heredó con Juan Pedro Lacoste el negocio de vinos del irlandés Patrick Murphy, y su pleito contra el gremio de vinateros acabó en la Real Orden de 1778 que liberalizó el comercio del vino. De su casa salió en 1822 la bodega Pedro Domecq.
- **Adèle Domecq, sobrina de tu 5.º abuelo Pierre Pascal (nº 64).** Fue el primer amor de John Ruskin, el gran crítico de arte inglés, en 1836, y los padres de ambos llegaron a pensar en casarlos.
- **Pedro Lacave Miramont, hermano, según todo indica, de tu 6.º abuelo Jean-Pierre (nº 208).** Nacido en Navarrenx, a pocos kilómetros de la cuna de los Domecq, fundó en Cádiz la casa de vinos Lacave en 1810. En 1821 se casó con la jerezana Ana María Lacoste Salazar, sin descendencia.
- **Francisco Vergara Lorea (nº 192, deducido), 1726.** Del valle del Roncal a las bodegas de El Puerto de Santa María. De la misma familia salió Mateo Vergara Quesada (1871–1954), dueño de las fábricas de hielo y de lápices de Jerez.
- **Tomasa de la Tixera y Menchaca (nº 137).** Heredera de una bodega de Jerez fundada en 1650 con la marca CZ. Al casar en 1791 con Pedro Agustín Rivero y de la Herrán (nº 136) nació la casa Rivero-CZ; su hijo Joaquín (nº 68), caballero de Carlos III, presidió el Ayuntamiento de Jerez.
- **Manuel María González Ángel (nº 70), el fundador de González Byass (1835).** Su tío José Ángel, el «Tío Pepe», dio nombre al vino más famoso de la casa. Su hija Emilia es tu trastatarabuela, y como está en la rama Domecq–Rivero desciendes de él por las dos vías.
- **Pedro Domecq Loustau y Carmen Núñez de Villavicencio (nº 32–33).** Él creó hacia 1874 el brandy Fundador, el primero de Jerez. Juntos fundaron colegios y asilos, y van camino de los altares.
- **Mariano Pardo de Figueroa, «Doctor Thebussem», hermano de tu trastatarabuela Josefa (nº 37).** Escritor y gastrónomo, primer cartero honorario de Correos (1880) y caballero de Santiago. Su seudónimo es un anagrama de «embustes».
- **Manuel Gómez-Imaz (nº 46).** Erudito sevillano nacido en La Habana, académico de Buenas Letras y gran coleccionista de la Guerra de la Independencia. Publicó el inventario de las 999 obras que los franceses se llevaron de Sevilla en 1810.
- **Dos ministros: José Gómez-Imaz y Simón, hermano de Manuel, y Carlos Cañal y Migolla, su yerno.** El primero, contralmirante, fue ministro de Marina en 1899–1900. El segundo fue ministro de Abastecimientos en 1919, el primer ministro de Trabajo de España en 1920–1921 y, durante unos pocos días de 1922, ministro de Gracia y Justicia.
- **José de Mora-Figueroa y Gómez-Imaz, hermano de tu bisabuela María Francisca (nº 11).** VIII marqués de Tamarón, catedrático, historiador, académico de la Historia y alcalde de Jerez.
- **María del Carmen de la Rocha y Pérez (nº 53).** I marquesa de Fiel Pérez Calixto (1894), título heredado del que Fernando VII concedió en 1820 a su medio tío quiteño.
- **Pedro Pérez Muñoz (nº 214) y Joaquín de Molina y Zulueta (nº 430), en Quito.** El primero, malagueño de Colmenar, fue alcalde de Quito en 1797 y escribió unas cartas sobre la rebelión de 1809–1815; murió en Jerez en 1842. El segundo, su suegro, jefe de escuadra, presidió la Real Audiencia de Quito en 1810–1811.
- **Salvador Meléndez Bruna (nº 146).** Combatió en Trafalgar, gobernó Puerto Rico de 1809 a 1820 y fue comendador de Calatrava. Su hermano Luis fue el I marqués de Negrón.
- **Francisco de Bruna y Ahumada, hermano de tu 7.ª abuela Teresa (nº 293).** Granada, 1719 – Sevilla, 1807. Rector de la Universidad de Sevilla, oidor decano de la Audiencia, teniente de alcaide de los Reales Alcázares, director de la Escuela de Bellas Artes y caballero de Calatrava. Tuvo la *Adoración de los Reyes Magos* de Velázquez (1619), hoy en el Prado; su sobrino Luis Meléndez la ofreció al rey. Es, casi con seguridad, el pariente «del Goya o el Velázquez» que se recordaba en la familia.
- **Agustín de Ahumada y Villalón, hermano de tu 8.ª abuela María Luisa (nº 587).** Virrey de Nueva España de 1755 a 1760.
- **Ignacio Vázquez Gutiérrez (nº 94).** Alcalde de Sevilla hacia 1840, fundador del Banco Agrícola de Sevilla y presidente del Real Círculo de Labradores en 1861.
- **Bartolomé Bohórquez Rubiales (nº 20), diputado y senador.** Terrateniente de Ubrique, representó a la Sierra de Cádiz en siete legislaturas: seis como diputado por Grazalema desde 1899 y una como senador por Cádiz en 1919–1920.
- **Fermín Bohórquez Gómez, hermano de tu bisabuelo José (nº 10).** Compró en 1946 la ganadería que lleva su nombre; su hijo Fermín Bohórquez Escribano fue un célebre rejoneador.

## I · Tú
1. Pedro Domecq Vergara

## II · Padres
2. Pablo Domecq Bohórquez **[C]**
3. Beatriz Vergara Domecq **[C]**

## III · Abuelos
4. José Manuel Domecq Hidalgo **[C]**
5. Victoria Bohórquez Mora-Figueroa **[C]**
6. Eduardo Vergara Lacave (1940–2008) **[C]**
7. Beatriz Domecq López de Carrizosa († VI-2023) **[C]** — camarera de María Santísima de la Encarnación (Hermandad del Santo Crucifijo).

## IV · Bisabuelos
8. José Manuel Domecq Rivero (1895–1981), caballero de Calatrava **[C]** — casó el 12-X-1925 en San Miguel, Jerez.
9. María del Carmen Hidalgo Enrile (1897–1998) **[C]**
10. José Bohórquez Gómez **[C]** — hijo del diputado Bartolomé Bohórquez Rubiales y hermano del ganadero Fermín Bohórquez Gómez (1904–1973).
11. María Francisca de Mora-Figueroa y Gómez-Imaz (1907–2003) **[Á]**
12. Juan Vicente Vergara Sanchiz (1899–1974), bodeguero en Jerez («Juan Vicente Vergara, vinos y coñacs») **[D]** — casó en 1933 con Eugenia María Lacave Patero; en 1937 bautizaron en la Colegial de Jerez a su hijo Juan Pedro. **[Á]** desde la ronda 8 (árbol de Luis Manuel de Villena).
13. Eugenia María Lacave Patero (1912–2008) **[Á]**
14. Juan Pedro Domecq Rivero (1910–1995), ganadero de bravo **[C]**
15. Ángeles López de Carrizosa y Eizaguirre (n. 1918), dama de la Real Maestranza de Ronda **[Á]**

## V · Tatarabuelos (los dieciséis apellidos)
16. Pedro Domecq Núñez de Villavicencio (1869–1921), I marqués de Casa Domecq **[C]** — casó en Jerez el 26-XI-1892.
17. María Rivero González (Jerez, 15-IV-1869 – 25-II-1962) **[C]**
18. Salvador Hidalgo y Pardo de Figueroa (Medina Sidonia, 22-XI-1865 – 1939), II marqués de Pardo de Figueroa y V de Negrón **[C]**
19. María del Carmen Enrile y González de la Mota (17-V-1859 – 1901) **[C]**
20. Bartolomé Bohórquez Rubiales (Ubrique, 1862 – Jerez, 15-X-1925), terrateniente, diputado a Cortes por Grazalema desde 1899 y senador por Cádiz (1919–1920) **[C]** — dato de la familia, confirmado en el Senado, Geni y Geneanet.
21. Ana María Gómez Bohórquez († Jerez, 17-II-1940) **[C]** — casó en 1902 con su primo Bartolomé (tesis de Hernani del Castillo, UCA); madre de Ana María, José y Fermín Bohórquez Gómez. Hermana de María Josefa (Ubrique, 1871 – Jerez, 18-X-1938).
22. José de Mora-Figueroa y Ferrer (El Puerto de Santa María, 1871 – Jerez, 1929), VII marqués de Tamarón **[C]**
23. Victoria Gómez-Imaz Vázquez (n. h. 1870) **[C]** — su hermana María Candelaria casó con Carlos Cañal y Migolla, el primer ministro de Trabajo de España (1920–1921).
24. Juan Vicente Vergara Lassaletta (1831 – Jerez, 16-I-1900), bodeguero e industrial **[Á]**
25. María Josefa Sanchiz Quesada (1860–1934) **[Á]**
26. Pedro Lacave de la Rocha (1883–1926), II marqués de Fiel Pérez Calixto **[C]** — casó en Cádiz el 27-II-1908.
27. María Josefa Patero d'Etchecopar **[Á]** — casó en Cádiz el 27-II-1908; hermana de Francisco (n. 19-II-1881) y de Juan, comandante de Ingenieros († 16-IV-1935).
28. = nº 16 · 29. = nº 17
30. Pedro López de Carrizosa y Giles (1868–1930), I barón de Algar del Campo (1907) **[C]**
31. María Josefa (Josefa Catalina) de Eizaguirre y Darqui-Leguía (Ciudad de México, 1891 – 1973) **[C]** — casó en 1913.

## VI · Trastatarabuelos (4.º abuelos)
32. Pedro Domecq Loustau (Usquain, 10-IX-1824 – Saint-Gladie, 5-IX-1894), creador del brandy Fundador **[C]**
33. Carmen Núñez de Villavicencio y Olaguer-Feliú (Jerez, 21-X-1840 – 12-VII-1923), I marquesa de Domecq d'Usquain **[C]**
34. Tomás Rivero O'Neale (1835–1902) **[Á]** · 35. Emilia González de Soto (1841–1889), hija del fundador de González Byass **[C]** — casaron en 1865.
36. Baltasar Hidalgo y Meléndez (1831–1894), IV marqués de Negrón **[C]**
37. Josefa Pardo de Figueroa y de la Serna, I marquesa de Pardo de Figueroa (1927) **[C]** — hermana del «Doctor Thebussem».
38. Joaquín Enrile y Méndez de Sotomayor (1826–1886), teniente coronel de Artillería **[Á]** · 39. María de la Paz González de la Mota y Velázquez (1825–1895) **[C]** — casaron el 5-II-1855.
40. Fermín Bohórquez Zarco († 1883), juez municipal de Ubrique **[C]** · 41. Ana Rubiales Olmedo **[C]** — de Ubrique; padres del diputado Bartolomé y de Rafaela, Fermín (1870–1921), Rafael (1873–1940) y José Bohórquez Rubiales.
42. José Gómez Marín **[Á]** · 43. Josefa Bohórquez Romero **[Á]** — de Ubrique; padres de Ana María y de María Josefa. Hermandad probada por la esquela de 1938 (*Movimiento nobiliario*); nombres de los padres, por Geneanet.
44. José de Mora-Figueroa y Daza (1839–1909), VI marqués de Tamarón **[C]** · 45. Francisca Ferrer y Rabech (1852–1924) **[C]**
46. Manuel Gómez-Imaz Simón (La Habana, 3-VI-1844 – Sevilla, 1922), erudito y bibliógrafo, académico de Buenas Letras en Sevilla y gran coleccionista de la Guerra de la Independencia **[C]** · 47. Victoria Vázquez Rodríguez (n. 1849) **[C]** — hija de Ignacio Vázquez Gutiérrez, alcalde de Sevilla (nº 94).
48. Eduardo Vergara **[Á]** · 49. María del Pilar Lassaletta y Fesser (Cádiz, 11-X-1812 – Jerez, 24-X-1903) **[Á]**
50. Eliseo Sanchiz Basadre (Ferrol, 7-VI-1825 – 1902) **[Á]** · 51. Isabel Quesada Caugh (1842–1874) **[Á]** — ella era hermana de María Ana, la primera mujer de Juan Vicente Vergara Lassaletta.
52. Lorenzo Lacave Perrot (1846–1905), marqués consorte de Fiel Pérez Calixto **[Á]** · 53. María del Carmen de la Rocha y Pérez (Jerez, 1859–1926), I marquesa de Fiel Pérez Calixto (1894) **[C]** — el título sigue en la familia: hoy es V marqués su bisnieto Juan Lacave y Vergara. Hija de Francisco de Paula Rocha y Aranda y de María Josefa Pérez y Molina; casó el 21-VI-1882.
54. N. Patero **[D]** · 55. N. d'Etchecopar **[D]** — hija o nieta de Juan Pablo d'Etchecopar de Jauréguiberry (Libarrenx, 1791 – Cádiz, 1879), banquero y vicecónsul de Francia, y de Margarita Josefa Capdepon Lacoste (casados en Jerez en 1831), hija de Juan Bautista Capdepon y María Josefa Lacoste Salazar. Fuentes: Chaix d'Est-Ange, t. XVI; M. Vázquez-Fariñas, Revista de Historia de El Puerto, 66.
60. Francisco Javier López de Carrizosa y Pavón (1825–1882), VIII marqués de Casa Pavón y I de Mochales **[C]**
61. María del Rosario de Giles y Rivero (1837–1899) **[C]**
62. José Andrés Eizaguirre Ganchegui (Vergara, 1857 – Ciudad de México, 1910) **[C]** · 63. Josefa Darqui-Leguía Sánchez (Tampico, 1859 – Ciudad de México, 1891) **[C]** — casaron el 10-I-1889 en Sauceda de la Borda (Zacatecas). Filiación confirmada en el *Anuario de Historia de la Iglesia Andaluza* XIII (2020), nota 625.

## VII · 5.º abuelos
64. Pierre Pascal (Pedro Pascual) Domecq Lembeye (h. 1783–1848) **[C]** · 65. Marie de Loustau **[C]**
66. José Juan Núñez de Villavicencio y Angulo (1800–1875) **[C]** · 67. María Regla Olaguer-Feliú y González de Ceballos (1798–1864) **[C]**
68. Joaquín Rivero Tijera (1797–1868), caballero de Carlos III, maestrante de Zaragoza y presidente del Ayuntamiento de Jerez **[C]** · 69. Carmen O'Neale Saelices, de familia de origen irlandés **[Á]**
70. Manuel María González Ángel (Sanlúcar, 12-V-1812 – Jerez, 6-I-1887), fundador de González Byass **[C]** · 71. Victorina de Soto y Lavaggi **[C]** — casaron en 1837.
74. José María Pardo de Figueroa y Manso de Andrade (Arcos, 25-I-1800) **[Á]** · 75. María Luisa de la Serna y Pareja **[Á]**
88. José María de Mora-Figueroa y Arrafán (1804–1839) **[Á]** · 89. Josefa Daza y Caballero (1807–1887) **[Á]**
90. Federico Ferrer Sahuervain (Cádiz, h. 1825), dos veces diputado por El Puerto **[Á]** · 91. María del Carmen Rabech López **[Á]** — casaron en Cádiz el 16-XII-1843.
92. Francisco de Paula Gómez Imaz, natural de Cádiz **[D]** · 93. Manuela Simón **[D]** — padres del contralmirante José Gómez-Imaz y Simón, ministro de Marina en 1899–1900, y por lo mismo de Manuel.
72. Salvador Juan Manuel Hidalgo y Sarria (Cádiz, 1801–1838), oficial de Artillería **[Á]** · 73. Salvadora Meléndez y Beyens (n. 1809) **[Á]** — casaron en Tortosa el 12-I-1829.
94. Ignacio Vázquez Gutiérrez (Sevilla, 1807–1873), alcalde de Sevilla, fundador del Banco Agrícola de Sevilla y presidente del Real Círculo de Labradores (1861) **[Á]** · 95. Candelaria Rodríguez Ruiz **[Á]** — casaron en 1832.
98. Pedro José Lassaletta **[Á]** · 99. Juana Fesser Kirchmayr **[Á]** — comerciantes de Cádiz.
100. Juan Sanchiz Sanjurjo (n. 1791) **[Á]** · 101. Josefa Basadre Abona (n. 1784) **[Á]**
106. Francisco de Paula Rocha y Aranda **[Á]** · 107. María Josefa Pérez y Molina **[Á]** — por ella, la rama de Quito.
126. Salvador Darqui Leguía (n. 1817), comerciante en Tampico **[C]** · 127. Rosalía Sánchez Domínguez **[C]**
76. José Nicolás Enrile Desportes **[Á]** · 77. María del Carmen Méndez de Sotomayor y Bosolongo **[Á]**
78. Juan González de la Mota, comerciante de Jerez **[C]** · 79. Antonia Velázquez Gómez, de Medina Sidonia **[C]** — padres también de Ana, mujer de Antonio de Zulueta (Revista de Historia de El Puerto, 2023).
80. Bartolomé Bohórquez Marchán **[C]** · 81. Rafaela Zarco Morales **[C]** — abuelos paternos del diputado.
82. Rafael Rubiales **[C]** · 83. María Olmedo **[C]** — abuelos maternos del diputado.
102. José María Quesada Bardalona **[Á]** · 103. Marianne Caugh Burns **[Á]**
96. N. Vergara **[D]** · 97. N. Vegas **[D]** — padres probables de los hermanos Vergara y Vegas, bodegueros de El Puerto.
104. Pedro Lacave Soulé (n. 1809) **[Á]** · 105. Catalina Perrot Vignasse **[Á]**
120. José López de Carrizosa y Dávila (1800–1842) **[Á]** · 121. Vicenta María Pavón y López de Carrizosa, de los marqueses de Casa Pavón **[Á]**
122. Miguel de Giles y Fernández del Rivero (n. 1807) **[C]** · 123. Josefa Rivero de la Tixera **[C]**

## VIII · 6.º abuelos
128. Jean Domecq (h. 1759–1831) **[Á]** · 129. Catherine Lembeye Haurie (n. 6-I-1760) **[Á]**
132. José Núñez de Villavicencio y Fernández de Villavicencio (bautizado 19-II-1758), conde de Cañete del Pinar **[Á]** · 133. Inés de Angulo y Lasso de la Vega (1772–1845) **[Á]**
134. José Olaguer-Feliú y Heredia (bautizado en Barcelona el 27-IV-1747) **[Á]** · 135. Dionisia González de Ceballos y Garibay (Sanlúcar, 9-X-1754) **[Á]**
136. Pedro Agustín Rivero y de la Herrán (1762–1829), alcalde de la Santa Hermandad de Jerez **[C]** · 137. Tomasa de la Tixera y Menchaca, heredera de la bodega CZ **[C]** — casaron en Jerez el 21-XII-1791.
140. José Antonio González y Rodríguez, segoviano, visitador de las salinas reales **[C]** · 141. María del Rosario Ángel y Moreno, hermana del «Tío Pepe» **[C]**
142. Pedro Nolasco de Soto y Araco, de Briviesca, comerciante en México y Cádiz **[C]**
148. José María Pardo de Figueroa y Yuste de la Torre (Arcos, 1756) **[Á]** · 149. Vicenta Manso de Andrade **[Á]**
146. Salvador Meléndez Bruna (h. 1760–1828), marino en Trafalgar, gobernador y capitán general de Puerto Rico (1809–1820), comendador de Calatrava **[C]** · 147. María Lorenza Beyens y Beyens (Cádiz, 1771 – Medina Sidonia, 1835) **[Á]** — corrección: antes figuraba aquí su hermano Luis, I marqués de Negrón.
138. Enrique O'Neale Bray (1768–1838) **[Á]** · 139. María del Carmen Saelices Wandozell (El Puerto, n. 1765) **[Á]**
144. Salvador Hidalgo y Vidal **[Á]** · 145. Nicolasa Sarria y Desportes **[Á]**
150. Francisco de la Serna y Montes de Oca **[Á]** · 151. Rosa Pareja y Pérez **[Á]**
209. Jeanne Soulé (Castetbon, 1790–1874) **[Á]** — mujer de Jean-Pierre Lacave.
214. Pedro Pérez Muñoz (Colmenar, 1767 – Jerez, 1842), alcalde de Quito en 1797 y autor de unas cartas sobre la rebelión de 1809–1815 **[C]** · 215. María del Carmen de Molina y Zulueta **[C]**
154. Pedro Méndez de Sotomayor, maestre de campo **[Á]**
176. José María Mora-Figueroa y Duarte (1767–1841), V marqués de Tamarón **[Á]** · 177. Ana María Arrafán y Valdés (n. 1777) **[Á]**
192. Francisco Vergara Lorea (Urzainqui, Roncal, 1726), bodeguero en El Puerto desde 1765 **[D]**
180. Benito Ferrer **[Á]** · 181. Antonia Sahuervain **[Á]**
208. Jean-Pierre Lacave Miramont **[Á]** — hermano de Pedro Lacave Miramont (Navarrenx, 1776), fundador de Lacave y Cía.
244. Vicente de Giles y Castro (n. 1761) **[Á]** · 245. María Antonia Fernández del Rivero **[Á]**

## IX · 7.º abuelos
242. N. Pavón y Castilla **[D]** · 243. N. López de Carrizosa y Adorno **[D]** — padres de Vicenta Pavón, deducidos de los apellidos de su hermano Cayetano; ella sería hermana del nº 240, así que Vicenta se casó con su primo hermano.
240. Francisco Álvaro López de Carrizosa y Adorno (1760–1803), veinticuatro de Jerez, maestrante de Sevilla y patrono de la Fundación de Utrera **[Á]**
258. Arnaud Lembeye **[Á]** · 259. Marie Haurie **[Á]** (hermana de Juan Haurie)
264. José Antonio Núñez de Villavicencio y Zurita (1733–1791) **[Á]** · 265. Petronila Inés Fernández de Villavicencio y Villavicencio (n. 1736) **[Á]**
266. Gregorio José de Angulo y Tamariz (1747–1789) **[Á]** · 267. María Josefa Lasso de la Vega y Fernández de Bobadilla (1750–1825) **[Á]**
268. Tomás Olaguer Feliú **[Á]** · 269. María Josefa Heredia (Jaca, 1716) **[Á]**
294. Lorenzo Narciso Beyens Hurwing, caballero de Carlos III **[Á]** · 295. María Belén Beyens Geraldino **[Á]**
292. Antonio Meléndez y Maltés (Isla de León, 1705–1772), oidor de la Real Audiencia de Sevilla **[Á]** · 293. Teresa de Bruna y Ahumada (Palma de Mallorca) **[C]**
276. Patricio O'Neale Fernández **[Á]** · 277. María Antonia Bray Warnes **[Á]**
428. José Ramón Pérez y Fernández de Tejada **[Á]** · 429. María Muñoz y Molina **[Á]** — padres de Pedro Pérez Muñoz.
430. Joaquín de Molina y Zulueta († 1821), jefe de escuadra, presidente de la Real Audiencia de Quito (1810–1811) **[C]**
296. Francisco Manuel Pardo de Figueroa y Legobien **[Á]** · 297. Antonia Josefa Yuste de la Torre y Angulo **[Á]**
352. Diego Mora-Figueroa y Pertiet, III marqués de Tamarón **[Á]** · 353. Nicolasa Duarte y Castro Palomino **[Á]**

## X · 8.º abuelos
480. Álvaro López de Carrizosa Perea († 1770), veinticuatro de Jerez **[D]** · 481. Rosa María Adorno de Guzmán Dávila y Spínola **[D]**
528. Bruno Núñez de Villavicencio y Núñez de Villavicencio (n. 1695) **[Á]** · 529. Francisca de Zurita Haro y Auñón (n. 1701) **[Á]**
530. Lorenzo Antonio Fernández de Villavicencio y Spínola (1712–1773), III marqués de Valhermoso **[Á]** · 531. María Josefa Paula de Villavicencio **[Á]**
532. Francisco de Paula de Angulo y Fernández de Valenzuela (n. 1696) **[Á]** · 533. Inés Tamariz y Torres de Villavicencio (n. 1701) **[Á]**
534. Antonio García Lasso de la Vega y Rivas (Écija, 1708) **[Á]** · 535. Francisca Fernández de Bobadilla y Galindo **[Á]**
704. Ignacio Teodomiro Mora-Figueroa y Gutiérrez del Mazo, II marqués de Tamarón, caballero de Calatrava (1711) **[Á]** · 705. María Magdalena Pertiet y Boillot **[Á]**
584. José Meléndez Valdés y Cárdenas (Córdoba, n. 1669), regidor perpetuo de Cádiz **[Á]** · 585. Nicolasa Maltés Negrón de la Vega (Cádiz, n. 1676) **[Á]** — de los Maltés Negrón tomó nombre el marquesado de Negrón.
586. Andrés López de Bruna y Cabeza (Lucena), presidente de la Real Audiencia de Mallorca **[C]** · 587. María Luisa de Ahumada y Villalón (Ronda), hermana del virrey de Nueva España Agustín de Ahumada **[C]**

## XI · 9.º abuelos
1408. Diego Pablo de Mora-Figueroa, Miranda y Morales, I marqués de Tamarón (1712), caballero de Calatrava, vecino de Cádiz **[C]**
1058. Álvaro Diego de Zurita y Haro, marqués de Campo Real **[Á]** · 1059. María de Auñón **[Á]**
1060. Lorenzo Fernández de Villavicencio y Villavicencio (1665–1741), II marqués de Valhermoso **[C]** · 1061. María Manuela Spínola y Villaviciosa **[Á]**
1068. García Lasso de la Vega y Valbuena (n. 1679) **[Á]** · 1069. Ana Rivas Castroviejo Dávila **[Á]**
1170. José Maltés Negrón, coronel, que levantó a su costa el Regimiento de Ronda en 1704 **[Á]** · 1171. Josefa Gabriela de la Vega **[Á]**
1174. Bartolomé Félix de Ahumada y Mendoza (Ronda, n. 1661) **[C]** · 1175. Luisa Gertrudis de Villalón y Narváez **[C]** — padres del virrey Agustín de Ahumada y Villalón.

Las generaciones XII a XXV de la línea Villavicencio están en la tabla de arriba.

## Los cuatro costados y la Orden de Calatrava

Las órdenes militares piden probar la nobleza de sangre de los cuatro abuelos, cada uno por su primer apellido.

| Costado | Abuelo o abuela | Situación |
|---|---|---|
| Domecq | José Manuel Domecq Hidalgo (nº 4) | **Probado.** Tu bisabuelo José Manuel Domecq Rivero fue caballero de Calatrava. |
| Bohórquez | Victoria Bohórquez Mora-Figueroa (nº 5) | **Sin probar.** Ya se sabe quiénes eran (el diputado Bartolomé Bohórquez Rubiales y su ascendencia en Ubrique), pero no se conocen actos positivos de nobleza de esta rama. |
| Vergara | Eduardo Vergara Lacave (nº 6) | **Probable.** Si se documenta el enlace con Francisco Vergara Lorea (Urzainqui, 1726), serían del valle del Roncal, cuyos vecinos eran hidalgos por un privilegio confirmado en 1412. |
| Domecq | Beatriz Domecq López de Carrizosa (nº 7) | **Probado.** La misma línea: nieta del I marqués de Casa Domecq. |

- **¿Noble por los cuatro costados?** De sangre noble, sin duda, por muchas ramas. Pero en sentido estricto hoy solo están probados dos costados de cuatro.
- **¿Caballero de Calatrava?** La Orden es hoy honorífica y católica. El Real Consejo de las Órdenes Militares examina las pruebas de los cuatro costados y propone al Rey la concesión del hábito. Los Domecq te dan medio camino hecho; faltaría probar el costado Bohórquez y cerrar el Vergara.
- **Una vía más sencilla:** la Real Asociación de Hidalgos de España solo pide la línea de varonía (Domecq), con tres actos positivos de nobleza. El hábito de Calatrava de tu bisabuelo es uno de ellos.
- **Caballeros de órdenes y maestrantes en tu ascendencia directa.** Calatrava: nº 2.120, 1.408, 704, 146, 66, 18 y 8. Santiago: nº 16.960, además del Doctor Thebussem, que es pariente. San Juan: nº 534. Carlos III: nº 294, 68 y 122. Reales Maestranzas de Sevilla, Ronda y Zaragoza: nº 240, 68, 60, 18 y 15.

## Lagunas y pistas
- **Abuelos de Ana María Gómez Bohórquez (nº 84–87):** partida de bautismo en Nuestra Señora de la O (Ubrique) y expediente matrimonial de 1902, que dará también el grado de parentesco con su marido.
- **Padres de Eduardo Vergara Lacave (nº 12–13):** Juan Vicente Vergara Sanchiz y Eugenia María Lacave Patero, según el árbol de Luis Manuel de Villena; su acta de nacimiento (Jerez, 1940) lo dejaría documentado.
- **Los Darqui-Leguía (nº 126):** falta el pueblo vasco del que salió Salvador para Tampico; hay Darqui o Darquy en Bayona y Ustaritz desde el siglo XVII.
- **Eduardo Vergara (nº 48) y los Vergara del Roncal:** encaja por fechas, bodega y nombres, pero falta el documento. El libro de Alfonso de la Calle Vergara probablemente trae el árbol completo.
- **Enlace medieval y señores de Valhermoso (1543–1681):** ver la tabla de la línea más antigua.
- **Lacoste y Torquemada:** los Lacoste entran, con toda probabilidad, por la rama Patero d'Etchecopar (Margarita Capdepon Lacoste, nieta de los bodegueros Lacoste de Jerez, hidalgos por ejecutoria de 1797). De Torquemada no hay rastro; mirar los ascendientes de la señora Salazar.
- **López de Carrizosa entre 1479 y 1770:** faltan las generaciones entre Íñigo López de Carrizosa y Álvaro López de Carrizosa Perea, y el enlace con Rodrigo de Carrizosa (1266). Archivo Municipal de Jerez y archivo de la Fundación del Hospital de la Santa Resurrección de Utrera.
- **Padres de María Josefa Patero (nº 54 y 55):** faltan los nombres de pila. Buscar el testamento de Juan Pablo Echecopar (Cádiz, 27-X-1877; AHPC, protocolos, notaría 2, leg. 650, fols. 5.210-5.215) y la partida de matrimonio de 1908. No fue el padre ninguno de los dos marinos del apellido: murieron hacia 1868 y en 1878, y un hermano de María Josefa nació en 1881.
- **Otros eslabones:** enlace entre el II y el I marqués de Tamarón; el I marqués de Casa Pavón (Miguel José Pavón de Fuentes, Jerez, 1671) es casi seguro antepasado.
- **Archivos para seguir (no consultados; esta investigación es solo en línea):** Registro Civil de Jerez; Archivo Diocesano de Asidonia-Jerez (Jerez, Ubrique, Villamartín, Arcos, Medina Sidonia); Archivo Histórico Municipal de Ubrique (padrones); Archivo Municipal de Villamartín; Archivo Histórico Provincial de Cádiz (protocolos); Archivo General del Arzobispado de Sevilla (expedientes matrimoniales); Archivo Municipal de El Puerto de Santa María.
- **Obras:** *La familia Vergara del Norte al Sur* (Alfonso de la Calle Vergara); *El negocio del vino en la ciudad de Cádiz. Historia empresarial de Lacave y Compañía, 1810–1927* (M. Vázquez Fariñas y M. C. Cózar Navarro); *Notas genealógicas* del Doctor Thebussem (1888–1889); *La casa de Domecq d'Usquain* (J. A. Delgado y Orellana, 1966).

## Fuentes principales
- Real Academia de la Historia (DB~e): Lorenzo Fernández de Villavicencio (h. 1300–h. 1370), Lorenzo Fernández de Villavicencio y Benítez Melgarejo, Pedro Domecq y Núñez de Villavicencio, Antonio Olaguer Feliú y Heredia, Mariano Pardo de Figueroa, José y Manuel de Mora-Figueroa, Francisco Javier López de Carrizosa y Pavón, Manuel Gómez Imaz, José Gómez-Imaz y Simón, Carlos Cañal y Migolla, Manuel María González Ángel
- *En la España Medieval* (UCM): «El mayorazgo del veinticuatro Pedro Camacho de Villavicencio "el rico" (1507)»
- Wikipedia: Casa de Villavicencio, Marquesado de Valhermoso de Pozuela, Condado de Cañete del Pinar, Marquesado de Casa Domecq, Pedro Domecq Loustau, Pedro Domecq Lembeye, Carmen Núñez de Villavicencio, Marquesado de Pardo de Figueroa, Baronía de Algar del Campo, Marquesado de Casa Pavón, Manuel Gómez Imaz, Carlos Cañal y Gómez-Imaz, John Ruskin, Fermín Bohórquez (ganadería), Fermín Bohórquez Escribano, Orden de Calatrava, Manuel María González Ángel, Pedro Nolasco González de Soto, Rafael Rivero de la Tixera, Jean Haurie Nebout, Bodegas Fundador, Casa de López de Carrizosa
- Geneanet (árboles de Luis Manuel de Villena, Gonzalo Alonso, chamecu, Marc Le Chanony, Seminario de Genealogía Mexicana), Geni, FamilySearch, Genealogy.com
- Movimiento nobiliario 1937, Hidalgo & Suárez, Gente del Puerto, Betilo El Puerto, blog de J.-P. Domecq, Historia y Genealogía (palomatorrijos), Genealogías Canarias, Historias de Ubrique, blog de Manuel Cabello y Esperanza Izquierdo (Ubrique), La Voz del Sur
- Universidad de Málaga: historia empresarial de Lacave y Compañía (1810–1927)
- Nobleza y órdenes: Real Consejo de las Órdenes Militares, Real Asociación de Hidalgos de España, Ministerio de Cultura (Sección Órdenes Militares del Archivo Histórico Nacional), Hidalgos en la Historia y Gran Enciclopedia de Navarra (hidalguía del Roncal)
- López de Carrizosa: Los abuelos de mi historia, Blasonari, El barroco jerezano, La Voz del Sur (cripta de San Juan de los Caballeros), Fundación del Hospital de la Santa Resurrección de Utrera
- Bohórquez: datos de la familia (Pablo Domecq Bohórquez, 2026), Senado de España (expediente de Bartolomé Bohórquez Rubiales), Historias de Ubrique, blog de Manuel Cabello y Esperanza Izquierdo, UNED (*Elecciones y élites parlamentarias en Cádiz, 1903–1923*), Real Academia Matritense de Heráldica y Genealogía (*Movimiento nobiliario 1940*), Geni y Geneanet (chamecu)
- Revista Escaparate (González Byass), Gente del Puerto (Federico Ferrer Sahuervain), Gente de Cádiz (Pedro Lacave Miramont)
- Centro de Estudios Andaluces (inventario de Gómez Imaz, 1896), Museo Postal y Telegráfico (Doctor Thebussem), Auñamendi Eusko Entziklopedia (marqués de Saavedra)

La lista completa de enlaces está en la sección "Fuentes" de `arbol.html`.
