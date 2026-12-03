**[English](README.en.md)**

<p align="center">
  <img src="docs/assets/banner.png" alt="Cotorreando: dictado por voz para todo Windows" width="720">
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-157f35"></a>
  <img alt="Windows 10 y 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0f6b4a">
  <img alt="Sin nube" src="https://img.shields.io/badge/privacidad-sin%20nube-5a7d0e">
  <a href="https://github.com/alfiq/cotorreando/releases"><img alt="Versión" src="https://img.shields.io/github/v/release/alfiq/cotorreando?label=versi%C3%B3n&color=cb4426"></a>
</p>

# Cotorreando: dictado por voz para Windows

Cotorreando es dictado por voz para Windows que se adapta a tu voz y a tus palabras: aprende tu voz con menos de 3 minutos de lectura. Hablas y el texto aparece donde tengas el cursor: en el navegador, en el editor, en el chat, donde sea. Así de fácil, en casi cualquier programa de Windows.

<!--
  Demo pendiente: grabar docs/assets/demo.gif (ver docs/IDENTIDAD.md). Debe mostrar el texto saliendo
  mientras alguien habla y la esferita cambiando de estado (ondas al oír, tornasol al escribir).
  <p align="center"><img src="docs/assets/demo.gif" alt="Cotorreando escribiendo mientras hablas" width="720"></p>
-->

## Lo que la distingue

- **Aprende tu voz.** Lees 12 textos cortos y se entrena un adaptador LoRA en tu PC. Solo se usa si mejoró el reconocimiento. Ver [Entrenar tu voz](#entrenar-tu-voz-lora).
- **Aprende tus palabras y tus correcciones.** Aprende de lo que corriges y de tus palabras difíciles. Es opcional, y lo que guarda va cifrado. Ver [Aprende tus palabras y correcciones](#aprende-tus-palabras-y-correcciones) y [Privacidad](docs/PRIVACIDAD.md).
- **Todo en tu computadora.** Sin nube, sin cuentas y sin telemetría; tus datos guardados van cifrados. Ver [Privacidad](docs/PRIVACIDAD.md).
- **Escribe mientras hablas.** El texto sale durante la frase y solo se corrigen las últimas palabras. Ver [La cotorra en pantalla](#la-cotorra-en-pantalla).
- **Te avisa de un vistazo.** La esfera en pantalla muestra si te oye, si está escribiendo y si está cargando el modelo. Ver [La cotorra en pantalla](#la-cotorra-en-pantalla).
- **Cuatro modos de escucha.** Micrófono abierto, pulsar para hablar, activación por voz o con «oye cotorro». Ver [Cómo te escucha](#cómo-te-escucha).
- **Cancela el eco.** Quita el eco de tus bocinas, y si tecleas suelta la frase para no escribirte encima. Ver [Cómo te escucha](#cómo-te-escucha).
- **25 idiomas**, con puntuación y mayúsculas.
- **Arte hecho a mano.** La cotorra se dibujó a mano. Ver [Identidad](docs/IDENTIDAD.md).
- **Modelo propio e instalador sin permisos de administrador.** Ver [Usar tu propio modelo](#usar-tu-propio-modelo).
- **Gratis y de código abierto**, con licencia MIT. Ver [Preguntas frecuentes](#preguntas-frecuentes).

Todo pasa en tu computadora. Sin nube, sin cuentas y sin telemetría. Solo se conecta a internet
para bajar los modelos y, una vez al día, para ver si hay versión nueva. Si decides entrenar tu voz,
baja además las herramientas para hacerlo. Tu audio nunca se sube. Lo que dices es tuyo, punto.
Los detalles están en [Privacidad](docs/PRIVACIDAD.md) ([English](docs/PRIVACY.md)).

Por dentro usa [NVIDIA Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
sobre ONNX Runtime. Entiende 25 idiomas europeos y pone solito la puntuación y las mayúsculas.

## La cotorra en pantalla

Es una esfera que flota encima de todas las ventanas y te avisa de un vistazo:

- **Si te oye.** Cuando hablas, se deforma con tu voz y suelta ondas hacia afuera. Si no salen
  ondas, no te está oyendo. Desactivada se pone gris y quieta, y no gasta CPU en animarse.
- **Si está escribiendo.** Mientras pone el texto donde tengas el cursor, su relleno se vuelve
  tornasol y pasa por los colores del plumaje: menta, verde, lima, amarillo, naranja y rojo.
- **Si está cargando.** Un anillo gira a su alrededor mientras carga el modelo.

Escucha y escribe al mismo tiempo. El texto sale mientras hablas, con un retraso de ≈0,8 s con GPU
o ≈1,1 s solo con CPU. Lo que ya quedó definitivo no lo toca: solo corrige las últimas palabras
que está escribiendo en ese momento, y si mueves el cursor ni eso. Puedes hablar todo lo que quieras.
El tamaño lo eliges en Opciones.

- **Arrástrala** a donde quieras. Te sigue con un resorte y se acuerda de dónde la dejaste.
- **Clic derecho**: activar o desactivar, ocultar, opciones, calibrar mi voz, acerca de y salir.
- **Bandeja del sistema**: con clic izquierdo la muestras o la ocultas; con clic derecho sale el
  mismo menú.

## Cómo te escucha

| Modo | Cómo funciona |
|---|---|
| Micrófono abierto | Escucha siempre. Cada frase, separada por pausas, se escribe. |
| Pulsar para hablar | Mantén el atajo (`Ctrl+Win` de fábrica) mientras hablas. |
| Activación por voz | Solo reacciona cuando la voz pasa del umbral de energía. |
| Activación por palabra clave | Di «oye cotorro…» y te sigue escuchando unos segundos más. |

En todos los modos menos *pulsar para hablar*, el atajo prende o apaga el dictado.

**Si tecleas, suelta la frase que estabas dictando** para no escribirte encima. Retoma con la
siguiente frase después de un ratito, 1,2 s de fábrica, y ese tiempo lo puedes cambiar.

El umbral lo puedes poner a mano o dejar que lo calcule la app. Mide el ruido de fondo mientras no
hablas y lo pone 12 dB arriba.

El audio pasa por el procesador de WebRTC, que quita ruido, cancela el eco de tus bocinas y ajusta
el volumen solo. Así no se pone a escribir lo que dice el video que tienes abierto.

## Entrenar tu voz (LoRA)

Mientras más te conoce, mejor te entiende. En el menú elige **Calibrar mi voz…**, o ve a
**Opciones → Modelo**: lees en voz alta 12 textos cortos, unos 2,4 minutos por cada idioma que
elegiste al empezar (cualquiera de los 25 que entiende el modelo), y con eso se entrena un adaptador LoRA para el modelo.

Para entrenar hacen falta PyTorch y NeMo (~6 GB). **No vienen incluidos**: la app te avisa y los
instala aparte, solo si tú se lo pides. Los detalles están en [docs/LORA.md](docs/LORA.md).

## Aprende tus palabras y correcciones

Cotorreando también aprende de tus palabras. Es opcional: se activa en **Opciones → Privacidad →
Aprender de mis correcciones**, y necesita que hayas creado una contraseña.

- **Palabras en las que dudó.** Guarda la palabra, sin audio, cuando el modelo duda al reconocerla.
- **Correcciones.** Si cambias unas palabras por otras que suenan parecido, guarda la frase corregida
  con su audio. Si reescribes casi todo el texto, no cuenta.
- **Refuerzo al dictar.** Al dictar, el modelo se inclina por tus palabras y tus correcciones cuando
  duda entre palabras parecidas (el *boosting*, o impulso). Lo eliges en **Opciones → Modelo →
  Inclinarse hacia tus palabras**: *Automático* (solo si el entrenamiento de tu voz mide que acierta
  más con ella), *Siempre* o *Nunca*.

Todo se guarda cifrado en tu computadora, y no sale de ella. Para revisarlo, ve a **Opciones →
Privacidad → Ver mis datos…**: puedes escuchar, editar o borrar cada corrección, borrarlas todas, o
quitar palabras de tus listas. Lo que pasa del plazo de «Borrar datos con más de (días)» (180 días de
fábrica) se borra al abrir la app. Ver [Privacidad](docs/PRIVACIDAD.md).

## Preguntas frecuentes

**¿Funciona sin internet?** Sí. El reconocimiento de voz es offline: corre en tu computadora.
Necesitas conexión la primera vez, para bajar los modelos (y el *tokenizer* la primera vez que usas el
[refuerzo de tus palabras](#aprende-tus-palabras-y-correcciones)) y, si quieres, para entrenar tu voz; fuera de eso solo se conecta, como
mucho una vez al día, para ver si hay versión nueva.

**¿En qué se diferencia del dictado de Windows (`Win+H`)?** Según tu versión de Windows y tu
configuración, el dictado de Windows puede usar los servicios en línea de Microsoft. Cotorreando
reconoce la voz en tu equipo, se puede entrenar con tu voz y te deja elegir cómo escucha: micrófono
abierto, pulsar para hablar o activación (por voz o con palabra clave).

**¿Cuesta algo?** No. Es gratis y de código abierto, con licencia MIT.

**¿Sirve para transcribir voz en cualquier programa?** En casi todos. Escribe donde esté el cursor:
Word, el navegador, el correo, el chat o el editor de código. La excepción son las ventanas abiertas
como administrador: Windows no deja que un programa normal teclee en ellas, por seguridad. Si
necesitas dictar ahí, cierra Cotorreando y vuelve a abrirlo como administrador: si ya hay una copia
abierta, la nueva se cierra sola. Si tienes activado «Iniciar con Windows», al iniciar sesión otra
vez se abre de nuevo sin permisos de administrador.

**¿Qué idiomas entiende?** Español, inglés y otros 23 idiomas europeos, con puntuación y mayúsculas.

## Instalar y ejecutar

Necesitas Windows 10 u 11 y Python 3.10 o más nuevo.

```bash
pip install -e .
```

```bash
cotorreando
```

La primera vez baja el modelo (~670 MB) a `%LOCALAPPDATA%\Cotorreando\models`. Mientras baja ves
el progreso, con la cotorra encendiéndose poco a poco, y un botón para cancelar.

Antes de empezar revisa que tengas espacio. Cada archivo se baja como `.part` y solo se acepta si
su tamaño y su SHA-256, que publica Hugging Face, coinciden. Si no hay conexión, se corta o el
modelo no carga, Cotorreando te avisa y te deja elegir: reintentar (sigue donde se quedó), volver a
bajarlo, usar tu propio modelo o salir.

#### Usar tu propio modelo

Ve a **Opciones → Modelo → Elegir carpeta…**, o hazlo desde el aviso de error, y elige la carpeta
de otro modelo. Tiene que ser un NVIDIA NeMo **FastConformer-TDT**, por ejemplo Parakeet TDT 0.6B
v2 o v3, exportado a ONNX con la estructura de [onnx-asr](https://github.com/istupakov/onnx-asr):

| Archivo | Contenido |
|---|---|
| `nemo128.onnx` | preprocesador: entradas `waveforms`, `waveforms_lens` → espectrograma de 128 bandas mel |
| `encoder-model.onnx` o `encoder-model.int8.onnx` | entradas `audio_signal`, `length`; 2 salidas (submuestreo ×8, 80 ms por trama) |
| `decoder_joint-model.onnx` o `.int8.onnx` | entradas `encoder_outputs`, `targets`, `target_length`, `input_states_1`, `input_states_2`; 4 salidas; la primera trae los tokens, el blank y las duraciones TDT |
| `vocab.txt` | una línea `token índice` por token, `▁` marca el inicio de palabra, el índice más alto es el blank |
| `tokenizer.json` (opcional) | tokenizador de Hugging Face, para potenciar tus palabras |

El audio va a 16 kHz. Da igual si está cuantizado a int8 o en float32; si vienen los dos, usa el
int8. No sirven modelos RNN-T o CTC (su decodificador no predice duraciones), Whisper ni otras
arquitecturas, ni un `.nemo` sin exportar.

Antes de aceptar la carpeta, abre los tres grafos en ONNX Runtime y revisa sus entradas y salidas.
Ojo: con un modelo propio no se usan las adaptaciones LoRA, porque están entrenadas sobre el modelo
de fábrica.

### winget (pendiente)

El paquete `Alfiq.Cotorreando` está preparado para el repositorio comunitario de winget, pero
todavía no está publicado ahí. Por ahora, instala desde la
[página de Releases](https://github.com/alfiq/cotorreando/releases). Cuando Microsoft lo acepte,
bastará `winget install Alfiq.Cotorreando`; este apartado se actualizará entonces.

### Ejecutable

```bash
powershell -ExecutionPolicy Bypass -File build.ps1
```

Arma `dist\cotorreando.dist\Cotorreando.exe` con Nuitka y el instalador
`dist\Cotorreando-<versión>-setup.exe` con [Inno Setup](https://jrsoftware.org/isinfo.php)
(`winget install JRSoftware.InnoSetup`). El instalador no pide permisos de administrador.

### GPU

Usa `onnxruntime-directml`, que corre en CPU y aprovecha cualquier GPU con DirectX 12 si activas
«Usar GPU» en Opciones.

## Documentación

- [docs/DISENO.md](docs/DISENO.md): cómo está armado y por qué.
- [docs/LORA.md](docs/LORA.md): cómo se entrena el adaptador.
- [docs/DECISIONES.md](docs/DECISIONES.md): preguntas que resolvimos en el camino.
- [docs/IDENTIDAD.md](docs/IDENTIDAD.md): identidad visual, con logo, paleta, tipografía y tono.
- [docs/IDEAS.md](docs/IDEAS.md): ideas y pendientes.
- [docs/VERSIONES.md](docs/VERSIONES.md): cómo se numeran las versiones y cómo se publica una.
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md): licencias y créditos.
- [CONTRIBUTING.md](CONTRIBUTING.md): cómo reportar fallos, proponer ideas y aportar código.
- [SECURITY.md](SECURITY.md): cómo reportar una vulnerabilidad en privado.
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): las reglas de convivencia del proyecto.

## Créditos

Autor: **Alfiq** · [github.com/alfiq](https://github.com/alfiq) ·
[github.com/alfiq/cotorreando](https://github.com/alfiq/cotorreando)

La idea viene de [Handy](https://github.com/cjpais/handy) (MIT).
El modelo [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) es de NVIDIA,
bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); Ilya Stupakov lo convirtió a ONNX y
lo cuantizó a int8. Los demás componentes y sus licencias están en
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

El código de Cotorreando tiene licencia MIT.

## El aviso de Windows al instalar

El instalador no va firmado, así que Windows SmartScreen puede decirte «Windows protegió su PC» y
mostrarlo como de «Editor desconocido». No te asustes: pulsa **Más información** y luego
**Ejecutar de todos modos**.

Para comprobar que es el que publicamos, compara su SHA-256 con el de `SHA256SUMS.txt`, que viene en cada
[Release](https://github.com/alfiq/cotorreando/releases):

```powershell
Get-FileHash Cotorreando-setup.exe -Algorithm SHA256
```

Si no coinciden, no lo ejecutes y vuelve a bajarlo.
