from datetime import datetime

def chatbot():
    print("Chatbot Empresarial 🤖 listo. Escribe 'salir' para terminar o '!ayuda' para ver opciones.")
    historial = []

    while True:
        user_input = input("Tú: ").lower()
        historial.append(user_input)

        if user_input == "salir":
            print("Chatbot: Gracias por usar el asistente. ¡Hasta pronto!")
            print("Chatbot: Hoy conversamos sobre:", ", ".join(historial))
            break
        elif user_input in ["hola", "buenas", "hi"]:
            print("Chatbot: Bienvenido, ¿en qué puedo ayudarte hoy?")
        elif "hora" in user_input:
            print("Chatbot: La hora actual es", datetime.now().strftime("%H:%M"))
        elif "fecha" in user_input:
            print("Chatbot: La fecha actual es", datetime.now().strftime("%d/%m/%Y"))
        elif "dia" in user_input:
            print("Chatbot: El día de la semana es", datetime.now().strftime("%A"))
        elif "nombre" in user_input:
            print("Chatbot: Soy un asistente virtual diseñado para responder tus consultas.")
        elif user_input == "!ayuda":
            print("Chatbot: Puedo responder a: hola, hora, fecha, día, nombre, salir.")
        else:
            print("Chatbot: No tengo información sobre eso, ¿quieres intentar otra consulta?")
            
chatbot()
