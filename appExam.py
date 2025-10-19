import openai
openai.api_key = "TU_CLAVE_OPENAI"

def crear_prompt_exam(topic, num_pregs, num_pos_resp):
    prompt = f"Crea un examen de opción multiple sobre el tema {topic}, que tenga {num_pregs} preguntas."\
              +f"Cada pregunta podrá tener {num_pos_resp} posibles respuestas. "\
              +f"Si la respuesta es correcta, se agregará a cada pregunta el mensaje 'Respuesta correcta:'"
    return prompt

respuesta = openai.Completion.create(engine='text-davinci-003',
                                    prompt=crear_prompt_exam('Historia de la Informática',4,4),
                                    max_tokens=100,
                                    temperature=0.7,
                                    n=1)
# print(respuesta.choices[0].text)


def crear_vista_alum(exam, num_pregs):
    vista_alum = {1:''}
    num_preg = 1
    for line in exam.split("\n"):
        if not line.startswith("Respuesta correcta:"):
            vista_alum[num_preg] += line+'\n'
        else:
            if num_preg < num_pregs:
                num_preg +=1
                vista_alum[num_preg] = ''
    return vista_alum


res = crear_vista_alum(respuesta.choices[0].text, 4)

for key in res:
    print(res[key])

def extraer_resp(exam, num_pregs):
    resps = {1:''}
    num_preg = 1
    for line in exam.split("\n"):
        if line.startswith("Respuesta correcta:"):
            resps[num_preg] += line+'\n'
        else:
            if num_preg < num_pregs:
                num_preg +=1
                resps[num_preg] = ''
    return resps

res2 = extraer_resp(respuesta.choices[0].text, 4)

for key in res2:
    print(res2[key])
