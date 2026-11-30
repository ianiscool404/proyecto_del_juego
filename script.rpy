# =====================================================================
#  LO QUE NUNCA SE DIJO  -  Equipo Kintsuko
#  Basado en Blancanieves  |  Ren'Py 8.x
# =====================================================================
#  Convención de archivos (si no existen, se usan placeholders):
#    images/bg_<nombre>.png            ej: images/bg_cuarto.png
#    images/<personaje>_<estado>.png   ej: images/mica_cansada.png
#  Estados disponibles abajo en SPRITES.
# =====================================================================

# ---------------------------------------------------------------------
# PERSONAJES
# ---------------------------------------------------------------------
define mica   = Character("Micaela", color="#9ec5ff")
define marta  = Character("Marta", color="#d9a066")
define agus   = Character("Agustín", color="#8fd694")
define ema    = Character("Ema", color="#f2b8d0")
define sol    = Character("Sol", color="#ffd36b")
define mateo  = Character("Mateo", color="#c4a1ff")
define comp1  = Character("Compañera 1", color="#e6a0a0")
define enfer  = Character("Enfermera", color="#d0d0d0")
define unk    = Character("???")

# Canal extra para los sonidos
init python:
    renpy.music.register_channel("canal1", mixer="sfx")
    renpy.music.register_channel("canal2", mixer="sfx")

# ---------------------------------------------------------------------
# TRANSICIONES
# ---------------------------------------------------------------------
define fade_lento = Fade(0.6, 0.4, 0.6)
define fade_corto = Fade(0.3, 0.1, 0.3)
define disolver   = Dissolve(0.4)
define flash      = Fade(0.05, 0.0, 0.35, color="#ffffff")

# ---------------------------------------------------------------------
# CARGA DE IMÁGENES (con placeholder si falta el archivo)
# ---------------------------------------------------------------------
init -2 python:
    def spr(path, rol="girl"):
        if renpy.loadable(path):
            return path
        return Placeholder(rol, text=path)

    def bg(path, color="#222222"):
        if renpy.loadable(path):
            return path
        return Solid(color)

# Fondos
image bg cuarto    = bg("images/cuarto_micaela.jpeg")
image bg cocina    = bg("images/cocina.jpeg")
image bg cocina2   = bg("images/cocina2.jpeg")
image bg entrada   = bg("images/entrada_colegio.jpeg")
image bg entrada2   = bg("images/entrada_colegio2.jpeg")
image bg pasillo   = bg("images/pasillo.jpeg")
image bg aula      = bg("images/aula.jpeg")
image bg aula2     = bg("images/aula2.jpeg")
image bg aula2a    = bg("images/aula2a.jpeg")
image bg arte      = bg("images/salon_arte.jpeg")
image bg patio     = bg("images/patio.jpeg")
image bg bano      = bg("images/bano.jpeg")
image bg hospital  = bg("images/hospital.jpeg")

# ---------------------------------------------------------------------
# VARIABLES DE ELECCIÓN
# ---------------------------------------------------------------------
default acepto_cuaderno = False
default se_quedo_con_grupo = False

# =====================================================================
#  INICIO
# =====================================================================
label start:

    play music dark_piano fadein 1.0
    scene black
    show text "{size=34}Aviso de contenido{/size}\n\n{size=26}Este juego trata temas de acoso escolar, ciberacoso\ny autolesión.\nSi sos menor de 18 años, no es recomendable que jugués a este juego.{/size}" at truecenter with dissolve
    $ renpy.pause(3.5, hard=False)
    hide text with dissolve

    show text "{size=60}{b}LO QUE NUNCA SE DIJO{/b}{/size}" with dissolve
    pause 3.0
    hide text with dissolve

    show text "{size=40}PRESENTADO POR: KINTSUKO{/size}" with dissolve
    pause 3.0
    hide text with dissolve

    jump acto1_escena1

label acto1_escena1:

    # =================================================================
    #  ACTO I
    # =================================================================
    # ---- ESCENA 1: Cuarto de Micaela ----
    scene bg cuarto with fade_lento
    play music whatwentwe volume 4
    play canal1 alarm_clock loop
    play canal2 phone_vibration loop

    show micaela_cansada_m at slot2, entra_fade, respirar
    mica "..."
    play sound sfootsteps
    show micaela_cansada_m at p_cen, respirar with move
    play sound equip_item volume 2

    # ---- 2: INSERTO celular ----
    hide micaela_cansada_m with disolver
    window hide
    show publicacion_micaela at center
    with disolver
    $ renpy.pause(2.5, hard=True)
    hide publicacion_micaela
    show insultos_pantalla at center
    $ renpy.pause(2.5, hard=True)
    hide insultos_pantalla
    window show
    show micaela_cansada_m
    pause 0.5
    hide micaela_cansada_m
    show micaela_tprofundam at p_cen, respirar, temblar_suave
    mica "Otra vez no."

    menu:
        "Silenciar el teléfono y bajar a la cocina":
            jump escena3
        "Volver a cubrirse con la sábana":
            jump final1

# ---------------------------------------------------------------------
# FINAL 1  (opción: volver a cubrirse con la sábana)
# ---------------------------------------------------------------------
label final1:
    hide micaela_devastada_m
    show micaela_devastada at p_cen, respirar, temblar_suave
    stop music fadeout 2

    play canal2 notification_sound

    mica "..."
    play sound sfootsteps
    show micaela_devastada at slot2 with move
    play sound sheet_rustle volume 10

    # ---- 2B: INSERTO posición fetal ----
    scene mica_pfet with fade_corto
    window hide
    $ renpy.pause(1.5, hard=True)
    scene black with fade_lento
    play canal1 sobbing
    $ renpy.pause (5, hard=True)
    centered "{b}FINAL 1 DE 3: FUERA DE LÍNEA{/b}"

    stop canal1
    stop canal2
    jump creditos

label escena3:
    stop canal1
    stop canal2
    scene black with fade_corto
    play sound pasos
    # ---- ESCENA 3: Cocina ----
    play music musica_tension
    play canal1 radio_tuning
    play canal2 water_drop

    scene bg cocina with fade_corto
    show marta_resentidam at slot1, respirar with disolver
    show micaela_cansada2 at right, entra_der, respirar
    pause 1
    play sound sfootsteps
    show micaela_cansada2 at slot3, respirar with move
    hide micaela_cansada2
    show micaela_cansada2m at slot3, respirar

    play sound equip_item
    show micaela_cansada2m at slot3, respirar ,agarrar
    show mano_billete at truecenter with dissolve
    pause 0.5
    hide mano_billete with dissolve

    play sound phone_notification
    pause 2

    hide marta_resentidam
    show marta_iram at slot1, acercar, respirar
    hide micaela_cansada2m
    show micaela_humilladam at slot3, respirar
    marta "Y dale con el celular."
    marta "¿No podés dejar esa porquería por al menos un día? ¡Hacé algo útil por una vez en tu vida y salí a buscar laburo!"
    hide micaela_humilladam
    show micaela_iram at slot3, respirar, temblar_suave
    play sound equip_item
    show micaela_iram at slot3, respirar, agarrar
    with vpunch

    # ---- 4: INSERTO manzana ----
    window hide
    play sound manzana_aplastandose
    scene ins_manzana with fade_corto
    $ renpy.pause(2.5, hard=True)
    scene bg cocina2 with fade_corto
    window show
    show marta_iram at slot1, respirar, acercar
    show micaela_iram at slot3, respirar

    marta "¡Y no me ensucies la mesa que lo acabo de limpiar!"
    mica "Quedate tranquila que ya me voy."
    play sound sfootsteps
    show micaela_iram at slot3, sale_der
    stop canal1
    stop canal2
    stop music
    play sound door_slam
    with hpunch

    jump acto1_escena5

label acto1_escena5:

    play canal1 pasos
    scene black with fade_lento
    scene bg entrada with fade_lento
    play music sabbath
    play canal2 crowd_murmur
    show agustin_idle at right, entra_der, respirar with disolver

    show micaela_idle2m at p_izq, entra_izq, respirar
    stop canal1
    pause 1
    show agustin_idle at slot4 with move
    hide agustin_idle
    hide micaela_idle2m
    show micaela_desconfiadam at p_izq, respirar
    show agustin_amable at slot4, respirar
    agus "Eu, se te cayó el otro día."
    play sound equip_item
    show agustin_amable at slot4, asentir, respirar
    pause 0.5
    hide agustin_amable
    show agustin_acuaderno at slot4, respirar
    hide micaela_desconfiadam
    show micaela_brazosxm at p_izq, respirar
    mica "..."

    menu:
        "Aceptar el cuaderno":
            jump escena5a
        "Pasar de largo":
            jump escena5b

label escena5a:
    $ acepto_cuaderno = True
    hide micaela_brazosxm
    show micaela_idle2m at p_izq, respirar, asentir
    hide agustin_acuaderno
    show agustin_timido at slot4, respirar
    agus "Tu mochila... está medio..."

    # ---- 6A: INSERTO mochila ----
    scene ins_mochila with fade_corto
    $ renpy.pause(1.0, hard=True)
    scene bg entrada
    show micaela_idle2m at p_izq, respirar
    show agustin_timido at slot4, respirar
    with fade_corto

    agus "Si querés, en el recreo con los chicos te la arreglamos."
    hide micaela_idle2m
    show micaela_desconfiadam at p_izq, respirar, negar
    mica "Así aguanta. Gracias igual."
    hide agustin_timido
    show agustin_amable at slot4, respirar
    agus "Bueno, cualquier cosa avísame."
    hide agustin_amable
    show agustin_amablem at slot4, respirar
    show agustin_amablem at slot4, sale_der
    scene black with fade_lento
    jump escena6

label escena5b:
    $ acepto_cuaderno = False
    hide micaela_brazosxm
    show micaela_desconfiada at p_izq, respirar
    show micaela_desconfiada at p_izq, sale_izq
    hide agustin_acuaderno
    show agustin_scuaderno at slot4, respirar
    play sound equip_item
    show agustin_scuaderno at slot4, asentir
    pause 0.5
    hide agustin_scuaderno
    show agustin_sorprendido at slot4, respirar
    show agustin_sorprendido at center, with move
    show agustin_sorprendido at center, respirar, salto
    agus "Ah... ¡Te lo dejo en tu banco entonces!"
    scene black with fade_lento
    jump escena6

label escena6:
    stop music
    stop canal2
    window hide
    play music musica_tension
    play sound tire_screeching
    pause 2.5
    scene bg entrada2 with fade_lento
    show micaela_sumisam at p_izq, respirar, encogida with disolver
    play sound car_door_openclosed
    pause 2.3
    window show
    show ema_falsa at p_der, entra_der, respirar with disolver
    ema "¡Mica, gorda! Vení."

    show micaela_sumisam at slot1, respirar
    with move
    mica "..."

    hide ema_falsa
    show ema_enojada at p_der
    pause 0.25
    show ema_enojada at p_cen with move
    pause 0.5
    show ema_enojada at acercar, respirar
    ema "Te dije que vengas, ¿estás sorda hoy?"
    hide micaela_sumisam
    show micaela_humilladam at slot1, respirar, encogida
    mica "Perdón..."
    show ema_falsa at p_cen, respirar
    ema "Está bien, entremos, que parecés perro abandonado acá afuera."

    # ---- ESCENA 7: Pasillo ----
    stop music
    play sound pasos
    play music youandmeandher
    scene black with fade_lento
    play canal1 crowd_murmur
    scene bg pasillo with fade_lento

    show ema_burlona at left, respirar
    show micaela_humillada at right, respirar, encogida
    show companera_burlona at center, entra_izq, respirar
    with disolver

    comp1 "Che, Ema. ¿La trajiste de obra de caridad?"
    hide ema_burlona
    show ema_idle at left, asentir

    play sound giggle volume 7
    pause 1

    hide ema_idle
    show ema_patern at left, respirar
    show micaela_humillada at right, respirar
    ema "No sean malas, chicas. Micaela hace lo que puede con lo que tiene."
    hide ema_patern
    show ema_idle at left, respirar
    ema "Y siempre estaré ahí para darle una mano."
    hide ema_idle
    show ema_falsa at left, respirar
    ema "Para eso son las amigas, ¿no?"
    show micaela_humillada at right, asentir
    mica "Sí..."
    hide ema_falsa
    show micaela_humillada at right, respirar, temblar_suave
    show ema_burlona at left, respirar
    show companera_burlona at center, respirar
    ema "Bueno, yo me voy a clases, vos después vení, no te hagas la boluda y te escapes."
    pause 0.5
    show ema_burlona at left, sale_izq
    show companera_burlona at center, sale_izq
    show micaela_humillada at slot4, respirar
    with move
    mica "..."

    # ---- 8: INSERTO celular ----
    hide micaela_humillada with disolver
    show publicacion_foto
    window hide
    with disolver
    $ renpy.pause(3.0, hard=True)
    hide publicacion_foto
    show micaela_ira at slot4, temblar, respirar
    with disolver
    window show
    mica "La puta que me parió..."
    show micaela_ira at slot4, sale_izq

    jump acto2

# =====================================================================
#  ACTO II
# =====================================================================
label acto2:
    stop music
    play music whatwentwe volume 2.5
    scene black with fade_lento
    play canal1 crowd_whisper volume 3
    play canal2 chalkboard volume 1.5

    # ---- ESCENA 1: Aula ----
    scene bg aula2 with fade_lento
    pause 0.5
    play sound sfootsteps
    # ---- 2: INSERTO Ema con sus amigas ----
    scene ins_ema_amigas with fade_corto
    pause 1

    scene bg aula2 with fade_lento
    show companera_burlona at slot4, respirar
    show ema_fria at right, respirar
    with disolver

    show micaela_desconcertadam at slot1, entra_fade, respirar
    show ema_fria at right, acercar
    hide micaela_desconcertadam
    show micaela_humilladam at slot1, respirar
    ema "Hoy mejor sentate atrás, Mica. No da que nos vean tan pegadas después de esa foto."
    hide ema_fria
    show ema_falsa at right, respirar
    ema "...Es por tu bien."
    hide micaela_humilladam
    show micaela_sumisa at slot1, respirar
    mica "Sí... nos vemos después."
    play sound sfootsteps
    show micaela_sumisa at slot1, sale_izq
    hide ema_falsa with disolver
    hide companera_burlona with disolver
    scene bg aula2a with fade_lento
    play sound sfootsteps
    scene bg aula with fade_lento
    show micaela_desconfiadasm at p_izq, respirar

    if not acepto_cuaderno:
        # ---- 3: INSERTO cuaderno (variación: pasó de largo) ----
        scene ins_cuaderno with fade_corto
        $ renpy.pause(2.0, hard=True)
        scene bg aula
        show agustin_idle at p_der, respirar
        show micaela_sorprendida at slot2, respirar, salto
        with fade_corto
        mica "..."

    show agustin_timido at p_der, respirar
    agus "¿Querés... venir al salón de arte conmigo?"
    mica "Bueno... es mejor que estar acá."
    scene black with fade_lento

    # ---- ESCENA 4: Salón de arte ----
    stop canal1
    stop canal2
    stop music
    play music sabbath
    play sound sfootsteps
    scene bg arte with fade_lento
    show micaela_idle2m at p_izq, entra_izq, respirar
    show agustin_tranquilo at p_der, entra_der, respirar
    with disolver

    if acepto_cuaderno:
        hide agustin_tranquilo
        show agustin_amable at p_der, respirar
        agus "Listo. Con ese nudo tirás hasta fin de año."
        show micaela_felizm at p_izq, respirar, asentir
        mica "Gracias..."
    else:
        show agustin_tranquilo at p_der, respirar
        agus "Hacé doble nudo al final. Así no se suelta."
        show micaela_desconfiadam at p_izq, respirar
        mica "Ya sé."
        show agustin_sorprendido at p_der, respirar, salto
        agus "Ah, sí, mala mía."

    # ---- ESCENA 5: Llegan Sol y Mateo ----
    show mateo_feliz at p_cen, entra_der, respirar
    show sol_amable at p_der2, entra_der, respirar
    with disolver
    mateo "No sabés cómo hoy la de geo me rompió las pelotas."
    mateo "..."

    show mateo_incomodo at p_cen, respirar
    show micaela_desconfiada at p_izq, respirar, encogida
    mateo "Eu, Agus. ¿Trajiste visita? Pará... ¿vos no sos la piba de la foto que pasaron recién?"

    show mateo_incomodo at p_cen, temblar
    with hpunch
    show sol_enojada at p_der2, respirar, acercar
    sol "Callate, tarado."
    show sol_amable at p_der2, respirar
    sol "No le des cabida, siempre tira cualquiera."
    sol "¿Te das maña dibujando? Necesito que alguien me tire un centro con la perspectiva, porque entre los tres no pegamos una."
    show micaela_desconfiada at p_izq, respirar, normalizar
    mica "Sé un poco..."
    show micaela_idle at p_izq, respirar, asentir

    # ---- 5: INSERTO Ema en la puerta ----
    # play sound "audio/portazo.ogg"
    with vpunch
    scene ins_ema_puerta with fade_corto
    scene bg arte
    show micaela_idle at p_izq, respirar
    show agus serio at p_cen, respirar
    show sol amable at p_der, respirar
    show mateo idle at p_der2, respirar
    show ema sonrisa_falsa at p_izq2, entra_izq, respirar
    with fade_corto

    ema "Mica, querida, te busqué por todo el pasillo. Vení, YA."
    show ema fria at p_izq2, respirar, acercar
    ema "¿Y estos quiénes son?"
    show agus serio at p_cen, respirar, acercar
    agus "Estaba por mirar un dibujo con nosotros, Ema. Si se quiere ir, te avisa sola."

    show mica humillada at p_izq, respirar, encogida

    menu:
        "Quedarse en la mesa con Agustín, Sol y Mateo":
            $ se_quedo_con_grupo = True
            jump acto3_1a
        "Tomar la mochila y salir del salón con Ema":
            $ se_quedo_con_grupo = False
            jump acto3_1b


# =====================================================================
#  ACTO III - RUTA A (quedarse)
# =====================================================================
label acto3_1a:
    scene bg arte
    show agus serio at p_cen, respirar
    show sol amable at p_der, respirar
    show mateo idle at p_der2, respirar
    show mica humillada at p_izq, respirar
    show ema sonrisa_falsa at p_izq2, respirar
    with fade_corto

    show mica segura at p_izq, respirar, normalizar
    show ema tensa at p_izq2, temblar
    ema "Bueno, como quieras."
    show ema enojada at p_izq2, respirar, acercar
    ema "Después no me pidas que te cubra cuando te vuelvan a subir algo, Mica."

    show sol ironica at p_der, respirar
    sol "¿Cubrirla? Si la única que la estaba apretando recién eras vos."

    show mateo desafiante at p_der2, respirar, acercar
    mateo "Che, ¿querés que te filme cómo la amenazás o te tomás el palo sola?"
    show agus serio at p_cen, respirar, acercar
    agus "Ya escuchaste, Ema. Dejala tranquila."

    show ema enojada at p_izq2, temblar
    show ema burlona at p_izq2, respirar
    ema "Como quieras Mica, quedate sola con tu grupo de raritos, a mí me chupa un huevo."
    show ema burlona at p_izq2, sale_izq
    # play sound "audio/portazo.ogg"
    with vpunch
    hide ema
    show mateo picaro at p_der2, respirar
    mateo "Rubia tarada..."

    show mica sonrisa at p_izq, respirar
    mica "Gracias..."
    show sol amable at p_der, respirar
    sol "No te preocupes, me caía como el culo la mina igual."
    sol "Se cree la reina del mundo solo porque tiene plata."
    show mateo feliz at p_der2, respirar
    mateo "Mal. Se hace la bonita pero tiene más cosas metidas que Maradona."
    show agus tranquilo at p_cen, respirar
    agus "Mejor dejemos de hablar de ella..."
    agus "Ahora... ¿alguien me ayuda con la perspectiva? No traje regla."
    mateo "Qué boludo..."
    show mica feliz at p_izq, respirar, asentir
    mica "Sí..."

    # ---- Corte: dos semanas después ----
    scene black with fade_lento
    show text "{size=40}DOS SEMANAS DESPUÉS...{/size}" at truecenter with dissolve
    $ renpy.pause(2.2, hard=True)
    hide text with dissolve

    # ---- ESCENA 2A: Patio ----
    scene bg patio with fade_lento

    show mica idle at p_izq2, respirar
    show agus tranquilo at p_izq, respirar
    show sol amable at p_cen, respirar
    show mateo idle at p_der, respirar
    with disolver

    sol "Eu Mica, ¿viste lo de biología? No entiendo nada."
    mateo "Y si te mirás más las uñas que el pizarrón..."
    show sol enojada at p_cen, respirar, acercar
    sol "Callate, que no estás mejor que yo eh, señor se llevó Educación física."
    show mateo picaro at p_der, respirar
    mateo "Sí, la profe me tiene bronca."
    show sol ironica at p_cen, respirar
    sol "Sí sí sí, te creo."

    # ---- 3A: INSERTO celular ----
    show publicacion_foto
    with disolver
    $ renpy.pause(2.6, hard=True)
    show ema preocupacion_falsa at p_der2, entra_der, respirar
    ema "Mica, ya vi lo que acaban de subir. Vení conmigo antes de que te sigan destrozando."

    hide publicacion_foto
    show mica segura at p_izq2, respirar, normalizar
    mica "No hace falta, Ema. Ya elegí dónde quedarme."

    show ema sonrisa_falsa at p_der2, temblar
    ema "Bueno, hacé lo que se te cante, no soy tu mamá."
    show ema fria at p_der2, respirar
    ema "Pero después no vengas llorando conmigo."
    show agus serio at p_izq, respirar, acercar
    agus "Andate Ema, nadie te quiere acá."
    show ema burlona at p_der2, respirar
    ema "Sí sí, ya me voy, raritos."
    show ema burlona at p_der2, sale_der
    hide ema

    show sol amable at p_cen, respirar
    sol "Te saltaste una coma."
    show mica feliz at p_izq2, respirar, asentir
    mica "Sí, gracias."

    scene black with fade_lento
    show text "{size=38}FINAL 3 DE 3: CAMBIO DE RED{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve
    jump creditos


# =====================================================================
#  ACTO III - RUTA B (salir con Ema)
# =====================================================================
label acto3_1b:
    scene black with fade_lento
    scene bg pasillo with fade_lento

    show mica humillada at p_izq, respirar, encogida
    show ema burlona at p_cen, respirar
    show comp1 burlona at p_der, entra_der, respirar
    with disolver

    ema "Por suerte la rescaté a tiempo, chicas. Casi se queda pegada con los raros del salón."
    show comp1 burlona at p_der, respirar, acercar
    comp1 "Mirá esa costura trucha, Ema. ¿Ahora también te hacés la costurera profesional?"
    show ema autoritaria at p_cen, respirar, acercar
    ema "No sean malas. Ella hoy me lleva las cosas para compensar. Alcanzame el bolso hasta el aula, Mica."

    show mica humillada at p_izq, respirar, temblar_suave
    # play sound "audio/click_camara.ogg"
    with flash

    show ema autoritaria at p_cen, sale_der
    show comp1 burlona at p_der, sale_der
    hide ema
    hide comp1

    show mica humillada at p_izq, respirar
    show mica devastada at p_izq, temblar_suave
    # play sound "audio/timbre.ogg"

    scene black with fade_lento

    # ---- ESCENA 2B: Baño ----
    scene bg bano with fade_lento

    # ---- 3B: INSERTO ----
    show mica devastada at p_cen, respirar, temblar_suave with disolver
    mica "..."

    # play sound "audio/golpe_puerta.ogg"
    with vpunch

    show marta desesperada at p_der, entra_der, temblar
    show marta desesperada at p_der, acercar
    marta "¿Qué mierda tomaste, pendeja? ¡Escupí eso ya!"

    show mica devastada at p_cen, desplome

    scene black with fade_lento

    # ---- 4B: Hospital ----
    scene bg hospital with fade_lento
    # play sound "audio/maquinas.ogg" loop

    show enfer normal at p_cen, entra_fade, respirar with disolver
    enfer "El lavaje agarró a tiempo, señora. Por ahora sigue estable, pero todavía no reacciona."
    enfer "No hay nada más que podamos hacer hasta que reaccione. Lo lamento."
    hide enfer with disolver

    scene black with fade_lento
    show text "{size=38}FINAL 2 DE 3: SIN SEÑAL{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve
    jump creditos


# =====================================================================
#  CRÉDITOS
# =====================================================================
label creditos:
    scene black with fade_lento
    play music cierre_bgm

    show text "{size=34}Desarrollado por Kintsuko\n\nDaza David\nSharif Dib\nFrancisco Rey{/size}" at truecenter with dissolve
    $ renpy.pause(3.5, hard=True)
    hide text with dissolve

    show text "{size=34}Programadores\n\nDaza David\nSharif Dib{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve

    show text "{size=34}Guionistas\n\nDaza David\nFrancisco Rey{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve

    show text "{size=34}Arte\n\nFrancisco Rey{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve

    show text "{size=34}Música, SFX y BGM\n\nFrancisco Rey\nDaza David{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve

    show text "{size=60}LO QUE NUNCA SE DIJO{/size}" at truecenter with dissolve
    $ renpy.pause(3.5, hard=True)
    stop music fadeout 2.0

    scene black with fade

    show text "{size=42}¡GRACIAS POR JUGAR!{/size}" at truecenter with dissolve
    $ renpy.pause(3.5, hard=True)

    return
