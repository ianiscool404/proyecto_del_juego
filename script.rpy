# CHARS

define mica   = Character("Micaela", color="#9ec5ff")
define marta  = Character("Marta", color="#d9a066")
define agus   = Character("Agustín", color="#8fd694")
define ema    = Character("Ema", color="#f2b8d0")
define sol    = Character("Sol", color="#ffd36b")
define mateo  = Character("Mateo", color="#c4a1ff")
define comp1  = Character("Compañera 1", color="#e6a0a0")
define enfer  = Character("Enfermera", color="#d0d0d0")
define unk    = Character("???")

# Un canal extra para los soniditos
init python:
    renpy.music.register_channel("canal1", mixer="sfx")
    renpy.music.register_channel("canal2", mixer="sfx")

# TRANSICIONES EXT.

define fade_lento = Fade(0.6, 0.4, 0.6)
define fade_corto = Fade(0.3, 0.1, 0.3)
define disolver   = Dissolve(0.4)
define flash      = Fade(0.05, 0.0, 0.35, color="#ffffff")

init -2 python:
    def spr(path, rol="girl"):
        if renpy.loadable(path):
            return path
        return Placeholder(rol, text=path)

    def bg(path, color="#222222"):
        if renpy.loadable(path):
            return path
        return Solid(color)

# FONDOS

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
image bg patio2     = bg("images/patio2.jpeg")
image bg bano      = bg("images/bano.jpeg")
image bg hospital  = bg("images/hospital.jpeg")
image bg hospital2 = bg("images/hospital2.jpeg")
image bg coser     = bg("images/ins_coser.jpeg")
image bg coser2    = bg("images/ins_coser2.jpeg")

# VARIABLE DE ELECCIÓN

default acepto_cuaderno = False
default se_quedo_con_grupo = False

#  INICIO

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

    #  ACTO I

    # ---- ESCENA 1: Cuarto de Micaela ----
    scene bg cuarto with fade_lento
    play music whatwentwe volume 3
    play canal1 alarm_clock loop
    play canal2 phone_vibration loop
    play sound sigh volume 7
    show micaela_cansadam at slot2, entra_fade, respirar
    pause 2.5
    play sound phone_notification
    mica "..."
    play sound sfootsteps volume 2
    pause 0.5
    show micaela_cansadam at p_cen, respirar with move
    play sound equip_item volume 3

    # ---- 2: INSERTO celular ----
    hide micaela_cansadam with disolver
    window hide
    show phonescreen at center
    with disolver
    $ renpy.pause(1.5, hard=True)
    hide phonescreen
    show publicacion_micaela at center
    $ renpy.pause(1.5, hard=True)
    hide publicacion_micaela
    show insultos_pantalla at center
    $ renpy.pause(2.5, hard=True)
    hide insultos_pantalla
    window show
    show micaela_cansadam
    pause 0.5
    hide micaela_cansadam
    show micaela_tprofundam at p_cen, respirar, temblar_suave
    play sound littlecry volume 15
    mica "Otra vez no."

    menu:
        "Silenciar el teléfono y bajar a la cocina":
            jump escena3
        "Volver a cubrirse con la sábana":
            jump final1

# FINAL 1 DESPUÉS DE ELEGIR QUEDARSE EN LA CAMA

label final1:
    hide micaela_tprofundam
    show micaela_tprofunda at p_cen, respirar, temblar_suave
    stop music fadeout 2

    play canal2 phone_notification

    mica "..."
    play sound sfootsteps
    show micaela_tprofunda at slot2 with move
    play sound sheet_rustle volume 10
    play canal2 phone_notification volume 2
    # ---- 2B: INSERTO posición fetal ----
    scene mica_pfet with fade_corto
    window hide
    pause 2.5
    play canal2 phone_notification volume 3
    $ renpy.pause(1.5, hard=True)
    scene black with fade_lento
    play canal1 sobbing volume 3
    $ renpy.pause (5, hard=True)
    centered "{b}FINAL 1 DE 3: FUERA DE LÍNEA{/b}"

    stop canal1
    stop canal2
    jump creditos

label escena3:
    stop canal1
    stop canal2
    window hide
    scene black with fade_corto
    play sound pasos
    # ---- ESCENA 3: Cocina ----
    play music musica_tension
    play canal1 radio_tuning
    play canal2 water_drop

    scene bg cocina with fade_corto
    window show
    show marta_resentidam at slot1, respirar with disolver
    show micaela_cansada2 at right, entra_der, respirar
    pause 1
    play sound sfootsteps
    show micaela_cansada2 at slot3, respirar with move
    hide micaela_cansada2
    show micaela_cansada2m at slot3, respirar

    play sound equip_item volume 2
    show micaela_cansada2m at slot3, respirar ,agarrar
    show mano_billete at topright with dissolve
    pause 0.5
    hide mano_billete with dissolve

    play sound phone_notification
    pause 2

    hide marta_resentidam
    show marta_iram at slot1, acercar, respirar
    hide micaela_cansada2m
    show micaela_humilladam at slot3, respirar
    play sound grunting volume 4
    marta "Y dale con el celular."
    marta "¿No podés dejar esa porquería por al menos un día? ¡Hacé algo útil por una vez en tu vida y salí a buscar laburo!"
    hide micaela_humilladam
    show micaela_iram at slot3, respirar, temblar_suave
    play sound groan
    show micaela_iram at slot3, respirar, agarrar

    # ---- 4: INSERTO manzana ----
    window hide
    scene ins_manzana with fade_corto
    with vpunch
    play sound table_slam volume 5
    $ renpy.pause(2.5, hard=True)
    scene bg cocina2 with fade_corto
    window show
    show marta_iram at slot1, respirar, acercar
    show micaela_iram at slot4, respirar
    play sound grunting volume 4
    marta "¡Y no me ensucies la mesa que lo acabo de limpiar!"
    hide micaela_iram
    play sound groan
    show micaela_iramoc at slot4, respirar
    mica "Quedate tranquila que ya me voy."
    play sound sfootsteps
    hide micaela_iramoc
    show micaela_iram at slot4, sale_der
    stop canal1
    stop canal2
    stop music
    play sound door_slam
    with hpunch
    window hide
    jump acto1_escena5

label acto1_escena5:

    play canal1 pasos
    scene black with fade_lento
    scene bg entrada with fade_lento
    window show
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
    play sound huh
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
    window hide
    scene ins_mochila with fade_corto
    $ renpy.pause(1.0, hard=True)
    scene bg entrada with fade_corto
    window show
    show micaela_idle2m at p_izq, respirar
    show agustin_timido at slot4, respirar

    agus "Si querés, en el recreo con los chicos te la arreglamos."
    hide micaela_idle2m
    show micaela_desconfiadam at p_izq, respirar, negar
    mica "Así aguanta. Gracias igual."
    hide agustin_timido
    show agustin_amable at slot4, respirar
    agus "Cualquier cosa avísame."
    hide agustin_amable
    show agustin_amablem at slot4, respirar
    play sound sfootsteps
    show agustin_amablem at slot4, sale_der
    window hide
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
    window hide
    scene black with fade_lento
    jump escena6

label escena6:
    stop music
    stop canal2
    play music musica_tension
    play sound tire_screeching
    pause 2.5
    scene bg entrada2 with fade_lento
    play sound car_door_openclosed
    pause 2.3
    window show
    show ema_falsa at p_der, entra_der, respirar with disolver
    ema "¡Mica, gorda! Vení."
    show micaela_sumisam at p_izq, respirar, encogida with disolver
    pause 1
    show micaela_sumisam at slot1, respirar
    with move
    mica "..."

    hide ema_falsa
    show ema_enojada at p_der
    pause 0.25
    show ema_enojada at p_cen with move
    pause 0.5
    show ema_enojada at acercar, respirar
    play sound clearingt2
    ema "Te dije que vengas, ¿estás sorda hoy?"
    hide micaela_sumisam
    show micaela_humilladaocm at slot1, respirar, temblar
    mica "Perdón..."
    hide ema_enojada
    hide micaela_humilladaocm
    show micaela_sumisam at slot1, respirar
    play sound giggles
    show ema_feliz at p_cen, respirar, asentir
    ema "Está bien, entremos, que parecés perro abandonado acá afuera."
    window hide
    hide ema_feliz with moveoutleft
    hide micaela_sumisam
    show micaela_humillada at slot1, respirar
    pause 0.3
    hide micaela_humillada with moveoutleft
    scene black with fade_lento

    # ---- ESCENA 7: Pasillo ----
    stop music
    play sound pasos
    play music youandmeandher volume 1
    scene black with fade_lento
    play canal1 crowd_murmur volume 2
    scene bg pasillo with fade_lento
    window show

    show ema_burlonam at left, respirar
    show micaela_humillada at right, respirar, encogida
    show companera_burlona at center, respirar with disolver

    comp1 "Che, Ema. ¿La trajiste de obra de caridad?"
    hide ema_burlonam
    show ema_felizm at left, asentir

    play sound giggle volume 8
    pause 1

    hide ema_felizm
    show ema_paternm at left, respirar
    show micaela_humillada at right, respirar
    ema "No sean malas, chicas. Micaela hace lo que puede con lo que tiene."
    hide ema_paternm
    show ema_felizm at left, respirar
    ema "Y siempre estaré ahí para darle una mano."
    hide ema_felizm
    show ema_falsam at left, respirar
    ema "Para eso son las amigas, ¿no?"
    play sound laughs
    show companera_burlona at center, respirar, asentir
    hide micaela_humillada
    show micaela_humilladaoc at right, respirar
    mica "..."
    hide micaela_humilladaoc
    show micaela_humillada at right, asentir
    mica "Sí..."
    hide ema_falsam
    show micaela_humillada at right, respirar, temblar_suave
    show ema_burlonam at left, respirar
    show companera_burlona at center, respirar
    ema "Me voy a clases, vos después vení, no te hagas la boluda y te escapes."
    pause 0.5
    hide ema_burlonam
    show ema_burlona at left, sale_izq
    pause 0.4
    show companera_burlona at center, sale_izq
    show micaela_humillada at slot4, respirar
    with move
    play sound littlecry volume 15
    mica "..."
    window hide
    play sound phone_notification
    pause 1.5
    hide micaela_humillada
    show micaela_desconcertada at slot4, respirar
    pause 1.5

    # ---- 8: INSERTO celular ----
    hide micaela_desconcertada with disolver
    show comentarios
    with disolver
    $ renpy.pause(3.0, hard=True)
    hide comentarios
    show micaela_iraoc at slot4, temblar, respirar
    hide micaela_iraoc
    show micaela_llantocm at slot4, respirar
    window show
    mica "La puta que me parió..."
    hide micaela_llantocm
    show micaela_tprofundacm at slot4, sale_izq
    play sound sfootsteps
    pause 0.5
    window hide
    jump acto2

#  ACTO II

label acto2:
    stop music
    play music whatwentwe volume 2.5
    scene black with fade_lento
    play canal1 crowd_whisper volume 4
    play canal2 chalkboard volume 2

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
    window show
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
    window hide
    show micaela_sumisa at slot1, sale_izq
    hide ema_falsa with disolver
    hide companera_burlona with disolver
    scene bg aula2a with fade_lento
    play sound sfootsteps
    scene bg aula with fade_lento
    show micaela_desconfiadam at p_izq, respirar

    if not acepto_cuaderno:
        # ---- 3: INSERTO cuaderno (variación: pasó de largo) ----
        scene ins_cuaderno with fade_corto
        $ renpy.pause(2.0, hard=True)
        scene bg aula
        show micaela_sorprendida at p_izq, respirar, salto
        with fade_corto
        mica "..."
    
    scene black with fade_corto
    play sound schoolbell
    stop canal1
    stop canal2
    pause 3.5
    scene bg aula with fade_corto
    window show
    show micaela_idle2m at p_izq, respirar
    show agustin_timido at p_der, respirar, temblar_suave
    agus "¿Querés... venir al salón de arte conmigo?"
    hide micaela_idle2m
    show micaela_desconfiadam at p_izq, respirar
    mica "¿Por qué? ¿Qué me vas a hacer?"
    hide agustin_timido
    show agustin_sorprendido at p_der, respirar, negar
    agus "¡Nada! Decía porque faltaste ayer y tal vez necesitabas ponerte al día con arte."
    hide micaela_desconfiadam
    show micaela_brazosxm at p_izq, respirar
    mica "...Dale. Es mejor que estar con las pesadas amigas de Ema."
    window hide
    scene black with fade_lento

    # ---- ESCENA 4: Salón de arte ----
    stop canal1
    stop canal2
    stop music
    play music sabbath
    play sound sfootsteps
    scene bg arte with fade_lento
    window show
    show micaela_idle2m at p_izq, entra_izq, respirar
    show agustin_tranquilo at p_der, entra_der, respirar
    with disolver

    if acepto_cuaderno:
        agus "Vení. La correa de tu mochila está por romperse, dejáme arreglarla."
        mica "...Bueno."
        scene bg coser2 with fade_corto
        pause 0.5
        agus "Listo. Con ese nudo tirás hasta fin de año."
        pause 0.5
        scene bg arte with fade_lento
        show agustin_amable at p_der, respirar with disolver
        show micaela_felizm at p_izq, respirar with disolver
        show micaela_felizm at p_izq, respirar, asentir
        mica "Gracias..."
        show agustin_amable at p_der, respirar, asentir
        agus "Te dije que te ayudaría."
    else:
        scene bg coser with fade_corto
        pause 0.5
        agus "Vení. Te presto mis cosas para que puedas arreglar la correa de tu mochila."
        agus "Hacé doble nudo al final. Así no se suelta."
        mica "Ya sé."
        agus "Ah, sí, mala mía."
        pause 0.5
        scene bg arte with fade_lento
        show agustin_amable at p_der, respirar with disolver
        show micaela_sonrisapm at p_izq, respirar with disolver
        show agustin_amable at p_der, asentir, respirar
        agus "Se te da bien, eh."
        hide micaela_sonrisapm
        show micaela_timidam at p_izq, respirar, asentir
        mica "Gracias..."

    # ---- ESCENA 5: Llegan Sol y Mateo ----
    hide micaela_timidam
    hide micaela_felizm
    play sound door_close
    play canal1 sfootsteps

    show micaela_sorprendidam at p_izq, respirar
    pause 0.5
    show micaela_sorprendidam at left, respirar, salto
    with move
    hide agustin_amable
    show agustin_sorprendido at p_der, respirar
    pause 0.5
    show agustin_sorprendido at right, respirar, salto
    with move
    play sound door_slam
    play canal1 sfootsteps
    hide micaela_sorprendidam
    show micaela_sumisam at left, respirar, encogida
    show mateo_feliz at slot25, entra_der, respirar
    show sol_amable at slot4, entra_der, respirar
    pause 0.5
    with disolver
    stop canal1
    hide agustin_sorprendido
    show agustin_tranquilo at right, respirar
    unk "No sabés cómo hoy la de geo me rompió las pelotas."
    hide mateo_feliz
    show mateo_incomodo at slot25, respirar
    hide sol_amable
    show sol_idle at slot4, respirar
    unk "..."

    hide micaela_sumisam
    show micaela_desconfiadam at left, respirar, encogida
    unk "Eu, Agus. ¿Trajiste visita? Pará... ¿vos no sos la piba de la foto que pasaron recién?"

    show mateo_incomodo at slot25, temblar
    hide sol_idle
    hide mateo_incomodo
    show mateo_adolorido at slot25, respirar
    show sol_enojada at slot4, respirar, pegar, acercar
    play sound punch volume 1
    with hpunch
    unk "Callate, Mateo. Sos un tarado."
    hide sol_enojada
    show sol_amable at slot4, respirar
    unk "No le des cabida, siempre tira cualquiera."
    mateo "Perdón, che. No fue con mala onda."
    hide mateo_adolorido
    show mateo_idle at slot25, respirar
    unk "Soy Sol, y él es Mateo."
    sol "¿Te das maña dibujando? Necesito que alguien me tire un centro con la perspectiva, porque entre los tres no pegamos una."
    hide micaela_desconfiadam
    show micaela_sorprendidam at left, respirar, normalizar
    pause 1
    hide micaela_sorprendidam
    show micaela_timidam at left, respirar, asentir
    mica "Sé un poco..."
    hide agustin_tranquilo
    show agustin_sorprendidom at right, respirar
    hide micaela_timidam
    show micaela_sorprendidam at left, respirar
    hide sol_amable
    show sol_sorprendida at slot4, respirar
    hide mateo_idle
    show mateo_sorprendido at slot25, respirar

    # ---- 5: INSERTO Ema en la puerta ----
    stop music
    play sound door_close
    with vpunch
    window hide
    scene ins_ema_puerta with fade_corto
    play sound sfootsteps
    pause 0.5
    scene bg arte with fade_lento
    show ema_tensa at center, asentir, respirar with disolver
    play sound clearingt volume 3
    pause 0.7
    play music decision_final
    show ema_falsa at center, respirar with disolver
    scene bg arte
    show ema_falsa at center, respirar
    window show
    show micaela_desconcertadam at left, respirar with disolver
    ema "Mica, querida, te busqué por todo el pasillo. Vení, YA."
    show ema_falsa at slot2 with move
    pause 0.2
    hide micaela_desconcertadam
    show micaela_sumisam at left, respirar, encogida
    hide ema_falsa
    show ema_friam at slot2, respirar, acercar
    ema "¿Y estos quiénes son?"
    show agustin_serio at right, respirar, acercar
    agus "Ella estaba por mirar un dibujo con nosotros, Ema. Si se quiere ir, te avisa sola."
    hide micaela_sumisam
    show micaela_humilladam at left, respirar, encogida

    menu:
        "Quedarse en la mesa con Agustín, Sol y Mateo":
            $ se_quedo_con_grupo = True
            jump acto3_1a
        "Tomar la mochila y salir del salón con Ema":
            $ se_quedo_con_grupo = False
            hide agustin_serio
            show agustin_sorprendido at right, respirar
            hide ema_friam
            show ema_burlonam at slot2
            hide ema_burlonam with moveoutright
            hide micaela_humilladam with moveoutright
            pause 0.15
            hide agustin_sorprendido
            show agustin_sorprendidom at right, respirar
            pause 0.5
            jump acto3_1b

#  ACTO III - RUTA A (quedarse con los pibes)

label acto3_1a:
    scene bg arte
    show agustin_serio at right, respirar
    show micaela_desconfiadam at left, respirar
    show ema_falsa at slot2, respirar
    with fade_corto
    hide ema_falsa
    show ema_tensa at slot2, temblar, respirar
    ema "Tsk, como quieras."
    hide ema_tensa
    show ema_enojada at slot2, respirar, acercar
    ema "Después no me pidas que te cubra cuando te vuelvan a subir algo, Mica."
    hide ema_enojada
    show ema_enojadam at slot2, respirar
    show sol_ironica at p_der, respirar, acercar
    sol "¿Cubrirla? Si la única que la estaba apretando recién eras vos."

    show mateo_desafiante at slot35, respirar, acercar
    mateo "Che, ¿querés que te filme cómo la amenazás o te tomás el palo sola?"
    show agustin_serio at right, respirar, acercar
    agus "Ya escuchaste, Ema. Dejala tranquila."

    show ema_enojadam at slot2, temblar
    hide ema_enojadam
    show ema_burlona at slot2, respirar
    play sound giggles
    ema "Cómo quieras, Mica. Quedate sola con tu grupo de raritos, a mí me chupa un huevo."
    hide micaela_desconfiadam
    show micaela_humilladam at left, respirar
    hide ema_burlona
    show ema_burlonam at slot2, respirar
    pause 0.2
    hide ema_burlonam with moveoutright
    play sound door_slam
    with vpunch
    show mateo_desafiante at slot25 with move
    hide mateo_desafiante
    show mateo_picaro at slot25, respirar
    show sol_ironica at slot4 with move
    hide sol_ironica
    show sol_amable at slot4, respirar
    hide agustin_serio
    show agustin_tranquilo at right, respirar
    mateo "Rubia tarada..."
    hide micaela_humilladam
    show micaela_seguram at left, respirar
    mica "Gracias..."
    hide mateo_picaro
    show mateo_feliz at slot25, respirar
    sol "No te preocupes, me caía como el culo la mina igual."
    sol "Se cree la reina del mundo solo porque tiene más que los demás."
    mateo "Mal. Se piensa que el colegio es su propio imperio."
    hide agustin_tranquilo
    show agustin_idle at right, respirar
    agus "Mejor dejemos de hablar de ella..."
    hide agustin_idle
    show agustin_timido at right, respirar
    agus "Ahora... ¿alguien me ayuda con la perspectiva? No traje regla."
    hide mateo_feliz
    show mateo_feliz2 at slot25, asentir, respirar
    mateo "Qué boludo..."
    hide micaela_seguram
    show micaela_sonrisapm at left, respirar, asentir
    hide agustin_timido
    show agustin_sorprendido at right, respirar, negar
    mica "Sí..."
    stop music fadeout 1.0

    # ---- Pantalla: dos semanas después ----
    window hide
    scene black with fade_lento
    show text "{size=40}DOS SEMANAS DESPUÉS...{/size}" at truecenter with dissolve
    $ renpy.pause(2.2, hard=True)
    hide text with dissolve

    # ---- ESCENA 2A: Patio ----
    scene bg patio with fade_lento
    window show
    play music soundtrack67
    play canal1 crowd_murmur volume 2
    show micaela_timidam at left, respirar
    show agustin_tranquilo at right, respirar
    show sol_amable at slot25, respirar
    show mateo_idle at slot4, respirar
    with disolver

    agus "Eu, Mica, ¿viste lo de biología? No entendí un choto."
    sol "¡Yo tampoco entendí nada!"
    hide mateo_idle
    show mateo_picaro at slot4, respirar
    mateo "Y si te mirás más las uñas que el pizarrón..."
    hide sol_amable
    show sol_sorprendidam at slot25
    hide sol_sorprendidam
    show sol_ironica at slot25, respirar, acercar
    sol "¡Callate! Qué no estás mejor que yo, eh. Tipo, ¿¡Cómo te vas a llevar Educación Física!?."
    hide mateo_picaro
    show mateo_sorprendidom at slot4, respirar, negar
    mateo "¡Es porque la profe me tiene bronca!"
    hide sol_ironica
    show sol_amable at slot25, respirar
    sol "Claro..., te creo."
    play sound group_laughter volume 7
    window hide
    hide micaela_timidam
    show micaela_felizm at left, asentir
    hide sol_amable
    show sol_feliz at slot25, asentir
    hide mateo_sorprendidom
    show mateo_feliz2 at slot4, asentir
    hide agustin_tranquilo
    show agustin_feliz at right, asentir

    pause 4.0
    stop canal1
    stop music
    play sound phone_notification volume 3
    hide micaela_felizm
    show micaela_desconcertadam at left, respirar
    scene bg patio2 with fade_lento
    show micaela_desconcertadam at left, respirar with disolver
    pause 2.0
    hide agustin_feliz
    hide mateo_feliz2
    hide sol_feliz
    hide micaela_felizm
    play canal1 heartbeat volume 3
    pause 2.5
    
    # ---- 3A: INSERTO celular ----
    play sound equip_item volume 3
    pause 0.5
    hide micaela_desconcertadam
    show publicacion_foto with disolver
    $ renpy.pause(2.6, hard=True)
    hide publicacion_foto with disolver
    show micaela_tprofundacmm at left, temblar, respirar
    play sound snapsound volume 7
    scene bg patio with fade_corto
    stop canal1
    show micaela_llantoc at left, respirar
    show agustin_sorprendido at slot25, respirar, acercar
    play canal1 crowd_murmur volume 2
    agus "Mica, ¿estás bien?"
    show mateo_sorprendidom at slot4, respirar, acercar
    mateo "Sí, te re quedaste colgada mirando la pantalla."
    show sol_enojada at right
    show mateo_sorprendidom at right with move
    show agustin_sorprendido at slot4 with move
    show sol_enojada at slot2 with move
    show sol_enojada at slot2, respirar, acercar
    hide agustin_sorprendido
    show agustin_idle at slot4, respirar
    hide mateo_sorprendidom
    show mateo_idle at right, respirar
    sol "Dejá eso. No merece la pena."
    sol "Dame el celular, ¿sí?"
    sol "Hay que saber cuando dejar el celular de lado y no darle cabida a la gente que te quiere hacer mal."
    show agustin_idle at slot4, asentir, respirar
    agus "Sol tiene razón. Dejá de mirar eso y vení a dibujar con nosotros."
    show mateo_idle at right, asentir, respirar
    mateo "Eso, y no te preocupes más por lo que suban. No vale la pena."
    play music esperanza2
    hide micaela_llantoc
    show micaela_tprofundacmm at left, respirar, asentir
    mica "Gracias..."
    hide sol_enojada
    show sol_feliz at slot2, respirar
    sol "No llores más, Mica. Nosotros te vamos a cuidar."
    hide agustin_idle
    show agustin_feliz at slot4, asentir, respirar
    hide mateo_idle
    show mateo_feliz at right, asentir, respirar
    show micaela_tprofundacmm at left, respirar, negar
    mica "Imposible no llorar cuando tengo tan buenos amigos."
    agus "Dale, Mica. Volvé a sentarte con nosotros."
    mateo "Sí, además tenemos que entregar este trabajo mañana, ja,ja."
    hide micaela_tprofundacmm
    show micaela_timidam at left, respirar, asentir
    mica "Bueno, bueno, ya voy."

    window hide
    scene black with fade_lento
    show text "{size=40}15 MINUTOS DESPUÉS...{/size}" at truecenter with dissolve
    $ renpy.pause(2.2, hard=True)
    hide text with dissolve

    scene bg patio with fade_corto
    show ema_prefalsa at p_der2, entra_der, respirar
    ema "Micaela, ya vi lo que acaban de subir. Vení conmigo antes de que te sigan descansando."

    hide publicacion_foto
    show micaela_sonrisapm at left, respirar with disolver
    mica "No hace falta, Ema. Ya elegí dónde quedarme."
    hide ema_prefalsa
    show ema_falsa at p_der2, temblar
    ema "Ugh, hacé lo que se te cante, no soy tu mamá."
    hide ema_falsa
    show ema_fria at p_der2, respirar
    ema "Pero después no vengas llorando conmigo."
    show agustin_seriom at center, respirar, acercar with disolver
    agus "Andate Ema, nadie te quiere acá."
    hide ema_fria
    show ema_burlona at p_der2, respirar
    ema "Lo que digan."
    hide ema_burlona
    show ema_burlonam at p_der2, sale_der
    window hide
    scene black with fade_corto
    scene patio with fade_corto
    window show
    show micaela_timidam at left, respirar with disolver
    show sol_amable at slot25, respirar with disolver
    sol "No olvides poner tu firma para la entrega."
    hide micaela_timidam
    hide sol_amable
    show sol_feliz at slot25, respirar
    show micaela_felizm at left, respirar, asentir
    mica "Ah, gracias."

    # ---- 5A: INSERTO FIRMA DE MICAELA ----
    window hide
    scene ins_firma with fade_corto
    pause 2.0
    scene black with fade_lento
    show text "{size=38}FINAL 3 DE 3: CAMBIO DE RED{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve
    stop canal1
    jump creditos

#  ACTO III - RUTA B (salir con ema)

label acto3_1b:
    play sound lfootsteps
    stop music
    play canal1 crowd_murmur volume 2
    play music youandmeandher
    window hide
    scene black with fade_lento
    pause 2.0
    scene bg pasillo with fade_lento
    show micaela_humilladam at left, respirar, encogida
    show ema_felizm at slot2, respirar
    show companera_burlona at right, entra_der, respirar
    with disolver
    window show
    ema "Por suerte la rescaté a tiempo, chicas. Casi se queda pegada con los raros del salón."
    play sound laughs
    show companera_burlona at right, respirar, acercar
    hide micaela_humilladam
    show micaela_humilladaocm at left, temblar_suave, respirar
    comp1 "Mirá esa costura trucha, Ema. ¿Ahora también te hacés la costurera profesional?"
    hide ema_felizm
    show ema_autoridadm at slot2, respirar, acercar
    hide micaela_humilladaocm
    show micaela_humilladam at left, respirar, encogida
    ema "Córtenla. Ella hoy me lleva las cosas para compensar. Alcánzame el bolso hasta el patio, Mica."

    play sound camera volume 7
    show companera_burlona at right, respirar, acercar
    hide micaela_humilladaocm
    show micaela_humilladam at left, respirar
    with flash
    pause 1.0
    show ema_autoridadm at p_cen, sale_der
    show companera_burlona at p_der, sale_der
    hide micaela_humilladam
    show micaela_tprofundacmm at left, respirar, temblar_suave
    play sound schoolbell volume 2
    pause 1.5
    window hide
    scene black with fade_corto
    pause 1.0
    play sound running volume 2
    stop music fadeout 6.0
    stop canal1
    scene bg entrada with fade_corto
    scene bg cocina with fade_corto
    scene black with fade_corto
    mica "..."

    # ---- ESCENA 2B: Baño ----
    play music final_hospital volume 0.8
    scene bg bano with fade_lento
    window show

    # ---- 3B: INSERTO ----
    show micaela_tprofundaoc at slot3, respirar, temblar_suave with disolver
    play canal1 sobbing2
    mica "..."
    window hide
    hide micaela_tprofundaoc
    show micaela_tprofunda at slot3, respirar
    show micaela_tprofunda at slot3, acercar, pegar

    play sound equip_item volume 3
    pause 1.5
    show pastillas at topleft with dissolve
    pause 0.5
    hide pastillas with dissolve
    hide micaela_tprofunda
    stop canal1
    show micaela_pastillas at slot3, respirar, asentir
    play sound pillbottle volume 2
    pause 0.5
    hide micaela_pastillas
    show micaela_tprofundaoc at slot3, respirar, temblar
    pause 1
    play sound swallowing volume 2
    hide micaela_tprofundaoc
    show micaela_vaso at slot3, respirar
    pause 4
    play canal1 sobbing2
    hide micaela_vaso
    show micaela_tprofundaoc at slot3, temblar, respirar, pegar
    mica "..."
    hide micaela_tprofundaoc
    show micaela_tprofunda at slot3, respirar
    pause 0.5
    show micaela_tprofunda at slot3, acercar, pegar
    hide micaela_tprofunda
    stop canal1
    show micaela_pastillas at slot3, respirar, asentir
    play sound pillbottle volume 2
    pause 0.5
    hide micaela_pastillas
    show micaela_tprofundaoc at slot3, respirar, temblar
    pause 1
    play sound swallowing volume 2
    hide micaela_tprofundaoc
    show micaela_vaso at slot3, respirar
    pause 4
    play canal1 sobbing2
    hide micaela_vaso
    show micaela_tprofundaoc at slot3, temblar, respirar

    play sound door_slam
    with vpunch
    pause 0.5
    show marta_ira at p_der, acercar, respirar
    hide micaela_tprofundaoc
    show micaela_tprofundam at slot3, respirar
    window show
    marta "¿Qué mierda tomaste, pendeja? ¡Escupí eso ya!"
    show marta_ira at p_der, pegar, respirar
    play sound slap volume 3
    hide micaela_tprofundam
    show micaela_tprofundaocm at slot3, temblar, respirar
    stop canal1
    pause 0.5
    play sound pillsdropping
    hide marta_ira
    show marta_resentida at p_der, respirar
    mica "¡...!"
    marta "¿Micaela?"
    play sound thud volume 3
    hide marta_resentida
    show marta_desesperada at p_der, acercar, respirar
    show micaela_tprofundaocm at p_cen, desplome
    window hide
    stop music fadeout 3.0
    scene black with fade_lento

    # ---- 4B: Hospital ----
    scene bg hospital with fade_lento
    play canal1 heartrate volume 3
    window show
    show enfermera at p_cen, entra_fade, respirar with disolver
    show marta_agotada at p_der, respirar with disolver
    enfer "El lavaje agarró a tiempo, señora. Por ahora sigue estable, pero todavía no reacciona."
    enfer "No hay nada más que podamos hacer hasta que reaccione. Lo lamento."
    show enfermera at p_cen, sale_der
    play sound door_slam
    scene bg hospital2 with fade_corto
    show marta_agotada at p_der, respirar with disolver
    show marta_agotada at slot3 with move
    pause 0.5
    hide marta_agotada
    show marta_agotadaoc at slot3, respirar, temblar
    pause 2.0
    hide marta_agotadaoc
    show marta_tristeza at slot3, respirar
    play sound llantofuerte volume 3
    window hide
    pause 4.5
    scene black with fade_lento
    show text "{size=38}FINAL 2 DE 3: SIN SEÑAL{/size}" at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    hide text with dissolve
    stop canal1
    stop sound
    jump creditos

#  CRÉDITOS

label creditos:
    scene black with fade_lento
    play music cierre_bgm

    show text "{size=34}Desarrollado por Kintsuko\n\nDaza David\nSharif Dib\nFrancisco Rey{/size}" at truecenter with dissolve
    $ renpy.pause(3.5, hard=True)
    hide text with dissolve

    show text "{size=34}Programadores\n\nDaza David{/size}" at truecenter with dissolve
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
