# 🤖 Asistente Bedrock

Una aplicación Streamlit que integra AWS Bedrock Agent para proporcionar un asistente inteligente capaz de procesar consultas y proporcionar respuestas contextualmente relevantes.

## 📋 Descripción

Esta aplicación crea una interfaz de chat interactiva que se conecta con Amazon Bedrock Agent, permitiendo a los usuarios realizar preguntas y obtener respuestas generadas por un agente inteligente. La aplicación mantiene el historial de conversación durante la sesión.

## ✨ Características

- **Chat interactivo**: Interfaz tipo ChatGPT para comunicarse con el agente
- **Integración con AWS Bedrock**: Utiliza AWS Bedrock Agent para procesar consultas
- **Historial de conversación**: Mantiene el registro de mensajes durante la sesión
- **Streaming de respuestas**: Procesa respuestas del agente en chunks
- **Interfaz amigable**: Diseño limpio y moderno con Streamlit

## 🛠️ Requisitos

- Python 3.8 o superior
- AWS Account con Bedrock Agent configurado
- Credenciales AWS válidas
- Bibliotecas Python: `streamlit`, `boto3`, `python-dotenv`

## 📦 Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd stramlit_autonomo
   ```

2. **Crear un entorno virtual (si no existe)**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**
   
   En Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   En macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```
   
   O instalar manualmente:
   ```bash
   pip install streamlit boto3 python-dotenv
   ```

## 🔐 Configuración

1. **Crear archivo `.env`** en la raíz del proyecto con las siguientes variables:

   ```env
   AWS_ACCESS_KEY_ID=tu_access_key_id
   AWS_SECRET_ACCESS_KEY=tu_secret_access_key
   AWS_SESSION_TOKEN=tu_session_token (opcional)
   AWS_DEFAULT_REGION=us-east-1
   BEDROCK_AGENT_ID=tu_agent_id
   BEDROCK_AGENT_ALIAS_ID=tu_agent_alias_id
   ```

2. **Obtener credenciales AWS**:
   - Inicia sesión en [AWS Management Console](https://aws.amazon.com/console/)
   - Navega a IAM > Users > Security credentials
   - Genera las credenciales necesarias con permisos para Bedrock

3. **Crear y configurar Bedrock Agent**:
   - Accede a Bedrock en AWS Console
   - Crea un nuevo Agent con los datos de tu API o base de datos
   - Guarda el `AGENT_ID` y `AGENT_ALIAS_ID`

## 🚀 Uso

1. **Ejecutar la aplicación**:
   ```bash
   streamlit run app.py
   ```

2. **Acceder a la interfaz**:
   - La aplicación se abrirá en `http://localhost:8501`
   - Escribe tu pregunta en el campo de entrada
   - El agente procesará la consulta y proporcionará una respuesta

## 📁 Estructura del Proyecto

```
stramlit_autonomo/
├── app.py                 # Aplicación principal
├── .env                   # Variables de entorno (no subir a repositorio)
├── venv/                  # Entorno virtual
└── README.md             # Este archivo
```

## 🔍 Cómo funciona

1. El usuario ingresa una pregunta en la interfaz
2. La pregunta se guarda en el historial de la sesión
3. Se invoca el método `invoke_agent` de Bedrock Agent Runtime
4. El agente procesa la consulta y devuelve la respuesta en chunks
5. La respuesta se muestra en la interfaz y se guarda en el historial
6. El usuario puede continuar la conversación

## 🐛 Solución de Problemas

### Error: "Faltan BEDROCK_AGENT_ID o BEDROCK_AGENT_ALIAS_ID"
- Verifica que el archivo `.env` existe en la raíz del proyecto
- Comprueba que las variables están configuradas correctamente
- Reinicia la aplicación después de actualizar `.env`

### Error de conexión con AWS
- Verifica que las credenciales AWS son válidas
- Comprueba que tienes permisos para acceder a Bedrock
- Asegúrate que la región AWS es correcta

### La aplicación no responde
- Verifica que tu sesión de AWS no ha expirado
- Comprueba la conexión a Internet
- Revisa los logs de la aplicación para más detalles

## 📝 Notas Importantes

- **Seguridad**: Nunca subas el archivo `.env` a un repositorio público
- **Costos**: Ten en cuenta que usar AWS Bedrock tiene costos asociados
- **Sesión**: Cada sesión de Streamlit tiene su propio `session_id` para mantener el contexto de la conversación

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, crea un pull request con tus cambios.

## 📄 Licencia

Este proyecto está disponible bajo la licencia MIT.

## 📞 Soporte

Para reportar problemas o sugerencias, por favor abre un issue en el repositorio.

---

**Última actualización**: Marzo 2026
