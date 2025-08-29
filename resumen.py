def load_transcription(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        transcription = file.read()
    return transcription

def generate_summary_gemini(transcription, format):
    import google.generativeai as genai

    prompt = f"""
    Eres un periodista. A partir de la siguiente transcripción de una entrevista, generá un artículo periodístico narrativo, emocional y bien estructurado, con el siguiente formato marcado. Debe leerse como una historia periodística humana y atrapante, no como una simple sucesión de preguntas y respuestas.
    FORMATO DE SALIDA:
    Debés seguir exactamente esta estructura, manteniendo los símbolos especiales como delimitadores:
    #Título impactante y representativo del tema central#

    *Introducción general:*
    Un párrafo introductorio que presente al entrevistado (nombre, profesión y rasgo distintivo), explique el contexto de la entrevista y anticipe los temas abordados. Debe tener un tono vívido, emocional y periodístico que atrape desde el inicio.

    ##Subtítulo del primer tema tratado##
    &Pregunta destacada formulada al entrevistado o planteo para contextualizar respuesta&
    **Respuesta del entrevistado en primera persona. Puede ser una cita textual poderosa o una paráfrasis emocional.**

    (Repetir este bloque por cada nuevo tema relevante, manteniendo subtítulos, preguntas y respuestas. Cada subtulo puede tener más de una pregunta o planteo y respuesta)

    %Conclusión final emocional o reflexiva sobre el entrevistado y su historia%
    INSTRUCCIONES PARA REDACTAR EL ARTÍCULO:

    ESTILO NARRATIVO Y TONO:
    El texto debe leerse como un artículo periodístico narrativo y humano, no como un cuestionario.
    El lenguaje debe ser natural, cálido y emocional, pero profesional, como en una entrevista publicada en La Nación.
    Usar siempre el pretérito, como en cualquier nota periodística bien escrita.
    Priorizar el uso de citas potentes y expresivas, pero si es necesario, podés parafrasear las respuestas manteniendo el tono íntimo y personal.
    Evitá datos triviales o anecdóticos que no aporten al perfil emocional o temático del entrevistado.

    IDENTIFICACIÓN DE VOCES (¿QUIÉN HABLA?):
    Siempre debe estar claro quién dice qué.
    Si se conoce el nombre del entrevistado, usalo (por ejemplo: Barili contó…).
    Si no se menciona el nombre, usá “el entrevistado” o “la entrevistada”.
    Para las preguntas (que van entre &) si no existe una pregunta textual, introduce el tema usando expresiones narrativas más naturales como:
    “Se le preguntó si...”
    “La charla derivó en...”
    “Le consultaron acerca de...”
    “Quiso saber qué opinaba sobre...”
    “Durante la conversación, surgió el tema de...”
    Podés usar ocasionalmente “el periodista” o “el cronista” para variar la narrativa.

    ESTRUCTURA TEMÁTICA:
    El artículo debe estar dividido en temas claros, cada uno con su subtítulo (##...##).
    Cada tema debe incluir al menos dos pares de pregunta (&...&) y respuesta (...).
    Los subtítulos deben representar el contenido emocional o reflexivo del tema (por ejemplo: El desarraigo como marca, El valor de la familia, La vocación como motor).
    Usá transiciones suaves entre temas para mantener una narrativa fluida.

    RESPUESTAS LARGAS O MONÓLOGOS:
    Si la entrevista incluye solo una o dos preguntas y el entrevistado responde con monólogos extensos y reflexivos:
    Usá igualmente la estructura general con #, *, ##, %.
    En vez de dividir en varias preguntas-respuestas, convertí la respuesta en un párrafo largo y continuo en primera persona, encuadrado entre ....
    Introducí ese monólogo con frases como:
    “Ante la consulta sobre...”
    “Se le preguntó acerca de...”
    “El entrevistado respondió con una reflexión extensa:”

    Ahora generá el artículo completo a partir de la siguiente entrevista, siguiendo todas estas instrucciones:
    Entrevista:
    {transcription}
    """

    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)
    return response.text

def generate_summary(transcription_file_path, format):
    transcription = load_transcription(transcription_file_path)
    return generate_summary_gemini(transcription, format)
